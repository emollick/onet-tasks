// SPDX-License-Identifier: UNLICENSED
// Barton Ridge Fleet Payments - Settlement Platform
// SettlementDollar (BRSD): the unit carriers are paid in and pumps are paid with on Haulway. 6 decimals.
// Implementation v1.1.1, verified 2025-11-20.
pragma solidity 0.8.24;

import {ERC20Upgradeable} from "@openzeppelin/contracts-upgradeable/token/ERC20/ERC20Upgradeable.sol";
import {AccessControlUpgradeable} from "@openzeppelin/contracts-upgradeable/access/AccessControlUpgradeable.sol";
import {PausableUpgradeable} from "@openzeppelin/contracts-upgradeable/utils/PausableUpgradeable.sol";
import {UUPSUpgradeable} from "@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";

contract SettlementDollar is ERC20Upgradeable, AccessControlUpgradeable, PausableUpgradeable, UUPSUpgradeable {
    bytes32 public constant GATEWAY_ROLE    = keccak256("GATEWAY_ROLE");
    bytes32 public constant PAUSER_ROLE     = keccak256("PAUSER_ROLE");
    bytes32 public constant COMPLIANCE_ROLE = keccak256("COMPLIANCE_ROLE");

    mapping(address => bool) public frozen;
    event Frozen(address indexed account, bool on);

    function decimals() public pure override returns (uint8) { return 6; }

    function mint(address to, uint256 amount) external onlyRole(GATEWAY_ROLE) { _mint(to, amount); }
    function burnFrom(address from, uint256 amount) external onlyRole(GATEWAY_ROLE) { _burn(from, amount); }

    function pause() external onlyRole(PAUSER_ROLE) { _pause(); }
    function unpause() external onlyRole(DEFAULT_ADMIN_ROLE) { _unpause(); }

    function setFrozen(address account, bool on) external onlyRole(COMPLIANCE_ROLE) {
        frozen[account] = on;
        emit Frozen(account, on);
    }

    /// @dev Every mint, burn, fuel authorisation and transfer passes through here.
    function _update(address from, address to, uint256 value) internal override whenNotPaused {
        require(!frozen[from] && !frozen[to], "frozen");
        super._update(from, to, value);
    }

    function _authorizeUpgrade(address) internal override onlyRole(DEFAULT_ADMIN_ROLE) {}
}
