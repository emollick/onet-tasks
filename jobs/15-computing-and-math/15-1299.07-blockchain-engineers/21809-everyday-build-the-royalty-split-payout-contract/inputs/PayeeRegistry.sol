// SPDX-License-Identifier: UNLICENSED
pragma solidity 0.8.28;

import {AccessControl} from "@openzeppelin/contracts/access/AccessControl.sol";

/// @title PayeeRegistry
/// @author Crosstimber Media Services, Royalty Systems
/// @notice Wallet, withholding rate and status for every royalty payee, keyed by the
///         payee ID used in the rights database.
/// @dev Deployed on Base 2026-05-19 (release payee-registry-1.0.0). Shared with the
///      label-portal and sync-licensing contracts.
contract PayeeRegistry is AccessControl {
    struct Payee {
        address wallet;
        uint16 withholdingBps;
        bool active;
        bool exists;
    }

    bytes32 public constant REGISTRAR_ROLE = keccak256("REGISTRAR_ROLE");
    uint16 public constant MAX_BPS = 10_000;

    mapping(uint32 payeeId => Payee) private _payees;

    event PayeeSet(uint32 indexed payeeId, address indexed wallet, uint16 withholdingBps, bool active);

    error UnknownPayee(uint32 payeeId);
    error InvalidWithholding(uint16 withholdingBps);
    error WalletRequired(uint32 payeeId);

    constructor(address admin, address registrar) {
        _grantRole(DEFAULT_ADMIN_ROLE, admin);
        _grantRole(REGISTRAR_ROLE, registrar);
    }

    /// @notice Create a payee or overwrite its record.
    /// @dev An inactive payee may have a zero wallet (wallet not yet verified).
    ///      An active payee may not. Records are never deleted.
    function setPayee(uint32 payeeId, address wallet, uint16 withholdingBps, bool active)
        external
        onlyRole(REGISTRAR_ROLE)
    {
        if (withholdingBps > MAX_BPS) revert InvalidWithholding(withholdingBps);
        if (active && wallet == address(0)) revert WalletRequired(payeeId);

        _payees[payeeId] = Payee({wallet: wallet, withholdingBps: withholdingBps, active: active, exists: true});
        emit PayeeSet(payeeId, wallet, withholdingBps, active);
    }

    /// @notice Current record for a payee. Reverts if the ID has never been set.
    function getPayee(uint32 payeeId)
        external
        view
        returns (address wallet, uint16 withholdingBps, bool active)
    {
        Payee storage p = _payees[payeeId];
        if (!p.exists) revert UnknownPayee(payeeId);
        return (p.wallet, p.withholdingBps, p.active);
    }

    function exists(uint32 payeeId) external view returns (bool) {
        return _payees[payeeId].exists;
    }
}
