// SPDX-License-Identifier: UNLICENSED
pragma solidity 0.8.24;

import {Script, console2} from "forge-std/Script.sol";
import {VmSafe} from "forge-std/Vm.sol";
import {IMemberRegistry, ISettlementDollar} from "../src/interfaces/INetworkContracts.sol";
import {TicketSettlement} from "../src/TicketSettlement.sol";

// Deploys TicketSettlement to UAT. Run from the root of the repository, in this order:
//
//   RPC=$(jq -r .rpcUrl config/network_uat.json)
//
//   1. Rehearse. Sends nothing and writes nothing.
//      forge script script/DeployTicketSettlement.s.sol --rpc-url $RPC --legacy --with-gas-price 0
//
//   2. Deploy. Asks for the password of the keystore account.
//      forge script script/DeployTicketSettlement.s.sol --rpc-url $RPC --legacy --with-gas-price 0 \
//          --account uat-deployer --broadcast
//
//   3. Record. Sends nothing. Checks the contract on the chain and writes deployments/uat/TicketSettlement.json.
//      forge script script/DeployTicketSettlement.s.sol --rpc-url $RPC --sig "record()"
//
// Step 3 is separate because Foundry runs a script through before it sends anything. Whatever step 2 wrote about the
// block or the code would describe the rehearsal, not the chain. Step 2 leaves the address for step 3 in
// deployments/uat/TicketSettlement.pending.json, and step 3 removes that file.
//
// To check the code, a member builds src/TicketSettlement.sol with the settings in foundry.toml and takes the
// keccak256 of the runtime code. The compiler ends that code with a digest of its inputs, remappings included, which
// may differ in a build made with bare solc. `runtimeCodeHashWithoutMetadata` leaves that ending out.

/// @title UAT deployment of TicketSettlement
contract DeployTicketSettlement is Script {
    string private constant ENV = "uat";
    string private constant FOLDER = "deployments/uat";

    struct Config {
        uint256 chainId;
        address registry;
        address settlementDollar;
        uint32 operatorNo;
        address operatorMain;
        address deployer;
    }

    /// @notice The node is on another chain than the config.
    error WrongChain(uint256 expected, uint256 actual);
    /// @notice There is no contract at this address.
    error NoCode(string name, address at);
    /// @notice The registry and the config do not agree on the Operator.
    error OperatorMismatch(uint32 operatorNo, address inConfig, address inRegistry);
    /// @notice What the contract says about itself is not what is in the config.
    error WiringMismatch(string name);
    /// @notice The code on the chain was not built from this source with these settings.
    error CodeMismatch(address at);
    /// @notice A deployment is already on record. Move the file away if a second one is really wanted.
    error AlreadyRecorded(string path);

    /// @notice Steps 1 and 2: checks the network, deploys, and checks the wiring.
    function run() external {
        if (vm.exists(_recordPath())) revert AlreadyRecorded(_recordPath());
        Config memory config = _readConfig();
        _checkNetwork(config);

        vm.startBroadcast(config.deployer);
        TicketSettlement settlement = new TicketSettlement(
            IMemberRegistry(config.registry), ISettlementDollar(config.settlementDollar), config.operatorNo
        );
        vm.stopBroadcast();
        _checkWiring(settlement, config);

        if (vm.isContext(VmSafe.ForgeContext.ScriptBroadcast)) {
            vm.createDir(FOLDER, true);
            vm.writeJson(vm.serializeAddress("pending", "address", address(settlement)), _pendingPath());
            console2.log("Sending. Now run step 3 for", address(settlement));
        } else {
            console2.log("Rehearsal only. Would deploy to", address(settlement));
        }
    }

    /// @notice Step 3: checks the contract on the chain and writes its deployment record.
    function record() external {
        Config memory config = _readConfig();
        _checkNetwork(config);
        address at = vm.parseJsonAddress(vm.readFile(_pendingPath()), ".address");
        _requireCode("TicketSettlement", at);
        TicketSettlement settlement = TicketSettlement(at);
        _checkWiring(settlement, config);
        if (keccak256(at.code) != keccak256(type(TicketSettlement).runtimeCode)) revert CodeMismatch(at);

        vm.serializeAddress("arguments", "registry_", config.registry);
        vm.serializeAddress("arguments", "settlementDollar_", config.settlementDollar);
        string memory arguments = vm.serializeUint("arguments", "operatorNo_", config.operatorNo);

        vm.serializeAddress("record", "address", at);
        vm.serializeUint("record", "chainId", block.chainid);
        vm.serializeUint("record", "blockNumber", settlement.deployedAtBlock());
        vm.serializeString("record", "constructorArguments", arguments);
        vm.serializeBytes32("record", "runtimeCodeHash", keccak256(at.code));
        string memory json =
            vm.serializeBytes32("record", "runtimeCodeHashWithoutMetadata", keccak256(_withoutMetadata(at.code)));
        vm.writeJson(json, _recordPath());
        vm.removeFile(_pendingPath());
        console2.log("Recorded in", _recordPath());
    }

    function _readConfig() private view returns (Config memory config) {
        string memory json = vm.readFile(string.concat("config/network_", ENV, ".json"));
        config.chainId = vm.parseJsonUint(json, ".chainId");
        config.registry = vm.parseJsonAddress(json, ".contracts.MemberRegistry");
        config.settlementDollar = vm.parseJsonAddress(json, ".contracts.SettlementDollar");
        config.operatorNo = uint32(vm.parseJsonUint(json, ".operator.memberNo"));
        config.operatorMain = vm.parseJsonAddress(json, ".operator.mainAddress");
        config.deployer = vm.parseJsonAddress(json, ".deployer.address");
    }

    function _checkNetwork(Config memory config) private view {
        if (block.chainid != config.chainId) revert WrongChain(config.chainId, block.chainid);
        _requireCode("MemberRegistry", config.registry);
        _requireCode("SettlementDollar", config.settlementDollar);
        _requireCode("operator multisig", config.operatorMain);
        address inRegistry = IMemberRegistry(config.registry).mainAddressOf(config.operatorNo);
        if (inRegistry != config.operatorMain) {
            revert OperatorMismatch(config.operatorNo, config.operatorMain, inRegistry);
        }
    }

    function _checkWiring(TicketSettlement settlement, Config memory config) private view {
        if (address(settlement.registry()) != config.registry) revert WiringMismatch("registry");
        if (address(settlement.settlementDollar()) != config.settlementDollar) {
            revert WiringMismatch("settlementDollar");
        }
        if (settlement.operatorNo() != config.operatorNo) revert WiringMismatch("operatorNo");
    }

    function _requireCode(string memory name, address at) private view {
        if (at.code.length == 0) revert NoCode(name, at);
    }

    /// @dev The last two bytes of the code give the length of the metadata before them.
    function _withoutMetadata(bytes memory code) private pure returns (bytes memory trimmed) {
        uint256 end = code.length - 2;
        end -= uint256(uint8(code[end])) * 256 + uint8(code[end + 1]);
        trimmed = new bytes(end);
        for (uint256 i = 0; i < end; ++i) {
            trimmed[i] = code[i];
        }
    }

    function _recordPath() private pure returns (string memory) {
        return string.concat(FOLDER, "/TicketSettlement.json");
    }

    function _pendingPath() private pure returns (string memory) {
        return string.concat(FOLDER, "/TicketSettlement.pending.json");
    }
}
