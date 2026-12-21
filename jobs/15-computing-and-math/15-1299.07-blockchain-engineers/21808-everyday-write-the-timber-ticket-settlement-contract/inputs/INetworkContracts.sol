// SPDX-License-Identifier: UNLICENSED
pragma solidity 0.8.24;

// Interfaces to the two contracts already live on UAT. Addresses are in network_uat.json.

/// @title Member Registry (Schedule A)
interface IMemberRegistry {
    enum Kind {
        None,
        Mill,
        Landowner,
        Logger,
        Forester,
        Operator
    }

    /// @notice Member whose current main address is `account`, or 0 if there is none.
    /// @dev A retired main address returns 0. Scale keys also return 0.
    function memberOf(address account) external view returns (uint32 memberNo);

    /// @notice Current main address of a member, or address(0) if the number is unknown.
    function mainAddressOf(uint32 memberNo) external view returns (address);

    /// @notice Kind.None if the number is unknown.
    function kindOf(uint32 memberNo) external view returns (Kind);

    /// @notice False if the member is suspended or the number is unknown.
    function isActive(uint32 memberNo) external view returns (bool);

    /// @notice True if `key` is the current scale key of mill `millNo`.
    function isScaleKey(uint32 millNo, address key) external view returns (bool);
}

/// @title Settlement dollar (CTSD)
/// @dev Standard ERC-20. 6 decimals: one cent is 10_000 units. No transfer fee.
///      Reverts on failure and also returns true on success.
interface ISettlementDollar {
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    function decimals() external view returns (uint8);
    function balanceOf(address account) external view returns (uint256);
    function allowance(address owner, address spender) external view returns (uint256);
    function approve(address spender, uint256 value) external returns (bool);
    function transfer(address to, uint256 value) external returns (bool);
    function transferFrom(address from, address to, uint256 value) external returns (bool);
}
