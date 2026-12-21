// SPDX-License-Identifier: BUSL-1.1
pragma solidity 0.8.24;

import {AccessControlUpgradeable} from "@openzeppelin/contracts-upgradeable/access/AccessControlUpgradeable.sol";

/// @title  AttestorPanels
/// @notice One three-seat signing panel per mill. A load ticket needs two of the three seats.
///           seat 0   mill scaler
///           seat 1   independent scaler
///           seat 2   Fish River settlement desk
/// @dev    v1.1.0  first release
///         v1.2.0  seat 1 may be left open at onboarding for mills that have not engaged an
///                 independent scaler yet; clearSeat() added so a departing scaler can be taken
///                 off the panel the same day
abstract contract AttestorPanels is AccessControlUpgradeable {
    bytes32 public constant PANEL_ADMIN_ROLE = keccak256("PANEL_ADMIN_ROLE");

    uint256 public constant SEATS = 3;
    uint256 public constant REQUIRED = 2;

    mapping(address mill => address[3] seats) internal _panel;

    event PanelOpened(address indexed mill, address seat0, address seat1, address seat2);
    event SeatSet(address indexed mill, uint8 indexed seat, address signer);
    event SeatCleared(address indexed mill, uint8 indexed seat, address signer);

    error PanelExists(address mill);
    error BadSeat(uint8 seat);
    error ZeroSigner();
    error SeatTaken(address signer);

    function openPanel(address mill, address seat0, address seat1, address seat2)
        external
        onlyRole(PANEL_ADMIN_ROLE)
    {
        address[3] storage p = _panel[mill];
        if (p[0] != address(0) || p[2] != address(0)) revert PanelExists(mill);
        if (seat0 == address(0) || seat2 == address(0)) revert ZeroSigner();
        if (seat0 == seat2) revert SeatTaken(seat0);
        // v1.2.0: seat1 optional at onboarding
        if (seat1 != address(0) && (seat1 == seat0 || seat1 == seat2)) revert SeatTaken(seat1);

        p[0] = seat0;
        p[1] = seat1;
        p[2] = seat2;
        emit PanelOpened(mill, seat0, seat1, seat2);
    }

    /// @notice Put a signer in a seat, replacing whoever is there.
    function setSeat(address mill, uint8 seat, address signer) external onlyRole(PANEL_ADMIN_ROLE) {
        if (seat >= SEATS) revert BadSeat(seat);
        if (signer == address(0)) revert ZeroSigner();
        address[3] storage p = _panel[mill];
        for (uint256 i = 0; i < SEATS; ++i) {
            if (p[i] == signer) revert SeatTaken(signer);
        }
        p[seat] = signer;
        emit SeatSet(mill, seat, signer);
    }

    /// @notice Take a signer off the panel. The seat stays open until setSeat() fills it.
    function clearSeat(address mill, uint8 seat) external onlyRole(PANEL_ADMIN_ROLE) {
        if (seat >= SEATS) revert BadSeat(seat);
        address old = _panel[mill][seat];
        delete _panel[mill][seat];
        emit SeatCleared(mill, seat, old);
    }

    function panelOf(address mill) external view returns (address[3] memory) {
        return _panel[mill];
    }

    /// @dev sigs[i] is the signature for seat i. Pass empty bytes for a seat that did not sign.
    ///      Signatures are tied to their seat, so one signer cannot be counted twice.
    function _countValid(address mill, bytes32 digest, bytes[] calldata sigs)
        internal
        view
        returns (uint256 n)
    {
        address[3] storage p = _panel[mill];
        for (uint256 i = 0; i < SEATS; ++i) {
            if (sigs[i].length != 65) continue;
            (bytes32 r, bytes32 s, uint8 v) = _split(sigs[i]);
            if (ecrecover(digest, v, r, s) == p[i]) ++n;
        }
    }

    function _split(bytes calldata sig) private pure returns (bytes32 r, bytes32 s, uint8 v) {
        r = bytes32(sig[0:32]);
        s = bytes32(sig[32:64]);
        v = uint8(sig[64]);
    }
}
