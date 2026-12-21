// SPDX-License-Identifier: UNLICENSED
pragma solidity 0.8.24;

import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {SafeERC20} from "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";

/// @title  RoyaltyPilot
/// @notice One-quarter pilot for Dog River Music Administration. Q4 2025 only.
///         Deployed on Base. See the activity export for the address and settings.
/// @author Aaron Kelly
contract RoyaltyPilot {
    using SafeERC20 for IERC20;

    IERC20  public immutable usdc;
    address public immutable owner;
    uint256 public immutable claimsCloseAt;

    bool    public locked;
    uint256 public totalAllocated;

    mapping(address => uint256) public allocation;
    mapping(address => uint256) public claimed;

    event Loaded(address indexed wallet, uint256 amount);
    event Locked(uint256 totalAllocated);
    event Claimed(address indexed wallet, uint256 amount);
    event Swept(address indexed to, uint256 amount);

    modifier onlyOwner() {
        require(msg.sender == owner, "not owner");
        _;
    }

    constructor(IERC20 usdc_, uint256 claimsCloseAt_) {
        usdc = usdc_;
        owner = msg.sender;
        claimsCloseAt = claimsCloseAt_;
    }

    /// Load amounts for the quarter. Can be called in batches until locked.
    function load(address[] calldata wallets, uint256[] calldata amounts) external onlyOwner {
        require(!locked, "locked");
        require(wallets.length == amounts.length, "length");
        for (uint256 i = 0; i < wallets.length; i++) {
            allocation[wallets[i]] += amounts[i];
            totalAllocated += amounts[i];
            emit Loaded(wallets[i], amounts[i]);
        }
    }

    /// After this nothing can be added or changed.
    function lock() external onlyOwner {
        require(!locked, "locked");
        require(usdc.balanceOf(address(this)) >= totalAllocated, "not funded");
        locked = true;
        emit Locked(totalAllocated);
    }

    function claim() external {
        require(locked, "not open");
        uint256 due = allocation[msg.sender] - claimed[msg.sender];
        require(due > 0, "nothing due");
        claimed[msg.sender] += due;
        usdc.safeTransfer(msg.sender, due);
        emit Claimed(msg.sender, due);
    }

    /// Return whatever is left once the claim period is over.
    function sweep(address to) external onlyOwner {
        require(block.timestamp >= claimsCloseAt, "claims still open");
        uint256 left = usdc.balanceOf(address(this));
        usdc.safeTransfer(to, left);
        emit Swept(to, left);
    }
}
