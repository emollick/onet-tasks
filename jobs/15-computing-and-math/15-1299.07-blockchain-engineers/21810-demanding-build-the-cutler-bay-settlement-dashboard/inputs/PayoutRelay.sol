// SPDX-License-Identifier: BUSL-1.1
pragma solidity 0.8.24;

import {AccessControl} from "@openzeppelin/contracts/access/AccessControl.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {SafeERC20} from "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";
import {IMessageTransmitter} from "./interfaces/IMessageTransmitter.sol";

/// @title  PayoutRelay
/// @author Tallo Trade Settlement, contracts team (H. Cunningham)
/// @notice Destination side of a cross-chain payout. The source escrow burns USDC
///         through StemRouter; our relayer picks up the attestation and calls
///         deliver(), which mints here and forwards to the grower in one go.
/// @dev    Base only for now (domain 6). Polygon PoS is domain 7.
contract PayoutRelay is AccessControl {
    using SafeERC20 for IERC20;

    bytes32 public constant RELAYER_ROLE = keccak256("RELAYER_ROLE");

    IERC20 public immutable usdc;
    IMessageTransmitter public immutable transmitter;

    event PayoutDelivered(bytes32 indexed invoiceId, address indexed grower, uint256 amount);

    error ReceiveFailed(bytes32 invoiceId);

    constructor(IERC20 usdc_, IMessageTransmitter transmitter_, address admin) {
        usdc = usdc_;
        transmitter = transmitter_;
        _grantRole(DEFAULT_ADMIN_ROLE, admin);
    }

    function deliver(bytes32 invoiceId, address grower, bytes calldata message, bytes calldata attestation)
        external
        onlyRole(RELAYER_ROLE)
    {
        uint256 before = usdc.balanceOf(address(this));
        if (!transmitter.receiveMessage(message, attestation)) revert ReceiveFailed(invoiceId);
        uint256 minted = usdc.balanceOf(address(this)) - before;
        usdc.safeTransfer(grower, minted);
        emit PayoutDelivered(invoiceId, grower, minted);
    }
}
