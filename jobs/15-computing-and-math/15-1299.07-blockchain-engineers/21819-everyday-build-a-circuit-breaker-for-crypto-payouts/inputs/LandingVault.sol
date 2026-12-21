// SPDX-License-Identifier: BUSL-1.1
pragma solidity 0.8.26;

/// LandingVault v1
/// Holds buyers' USDC and pays fishing vessels against fish tickets.
/// Deployed on Base, March 2025. Verified source. Do not edit, v2 lives in its own folder.

interface IERC20 {
    function transfer(address to, uint256 amount) external returns (bool);
    function transferFrom(address from, address to, uint256 amount) external returns (bool);
}

contract LandingVault {
    IERC20 public immutable usdc;

    address public owner;         // 2-of-3 Safe: Glenda, Margaret, Alan
    address public pendingOwner;
    address public operator;      // payout worker
    address public guardian;      // can pause, and nothing else
    bool public paused;

    event Deposited(address indexed from, bytes32 indexed buyerRef, uint256 amount);
    event PayoutSent(bytes32 indexed ref, address indexed to, uint256 amount);
    event OwnerWithdrawal(address indexed to, uint256 amount);
    event OperatorChanged(address indexed previous, address indexed current);
    event GuardianChanged(address indexed previous, address indexed current);
    event OwnershipTransferred(address indexed previous, address indexed current);
    event Paused(address indexed by);
    event Unpaused(address indexed by);

    error NotAllowed();
    error VaultPaused();
    error NotPaused();
    error ZeroAddress();
    error TransferFailed();

    modifier onlyOwner() {
        if (msg.sender != owner) revert NotAllowed();
        _;
    }

    constructor(IERC20 usdc_, address owner_, address operator_, address guardian_) {
        if (owner_ == address(0)) revert ZeroAddress();
        usdc = usdc_;
        owner = owner_;
        operator = operator_;
        guardian = guardian_;
    }

    /// Buyers fund the vault here. Works while paused.
    function deposit(bytes32 buyerRef, uint256 amount) external {
        if (!usdc.transferFrom(msg.sender, address(this), amount)) revert TransferFailed();
        emit Deposited(msg.sender, buyerRef, amount);
    }

    /// ref is our request id. v1 does not check whether a ref has been used before.
    function payout(bytes32 ref, address to, uint256 amount) external {
        if (msg.sender != operator) revert NotAllowed();
        if (paused) revert VaultPaused();
        if (to == address(0)) revert ZeroAddress();
        emit PayoutSent(ref, to, amount);
        if (!usdc.transfer(to, amount)) revert TransferFailed();
    }

    function pause() external {
        if (msg.sender != guardian && msg.sender != owner) revert NotAllowed();
        if (paused) revert VaultPaused();
        paused = true;
        emit Paused(msg.sender);
    }

    function unpause() external onlyOwner {
        if (!paused) revert NotPaused();
        paused = false;
        emit Unpaused(msg.sender);
    }

    /// Weekly fee sweep, and the way out in an emergency. Works while paused.
    function ownerWithdraw(address to, uint256 amount) external onlyOwner {
        if (to == address(0)) revert ZeroAddress();
        emit OwnerWithdrawal(to, amount);
        if (!usdc.transfer(to, amount)) revert TransferFailed();
    }

    function setOperator(address operator_) external onlyOwner {
        emit OperatorChanged(operator, operator_);
        operator = operator_;
    }

    function setGuardian(address guardian_) external onlyOwner {
        emit GuardianChanged(guardian, guardian_);
        guardian = guardian_;
    }

    function transferOwnership(address newOwner) external onlyOwner {
        pendingOwner = newOwner;
    }

    function acceptOwnership() external {
        if (msg.sender != pendingOwner) revert NotAllowed();
        emit OwnershipTransferred(owner, pendingOwner);
        owner = pendingOwner;
        pendingOwner = address(0);
    }
}
