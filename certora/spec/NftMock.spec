

methods {
    function totalSupply() external returns uint256 envfree;
    // we didnot made it envfree as then it fill use diff msg.sender and values 
    function mint() external;
    function balanceOf(address) external returns uint256 envfree;
}

invariant checkNeverZero()
    totalSupply() >= 0;

rule checkMintMintsOneNft() {
    env e;
    address minter;
    require(e.msg.value == 0);
    require(e.msg.sender == minter);

    mathint startingBalance = balanceOf(minter);
    require (startingBalance < 111111111111111111);
    currentContract.mint(e);
    mathint endingBalance = balanceOf(minter);

    // assert(to_mathint(balanceOf(minter)) == startingBalance + 1);
    assert(endingBalance == startingBalance + 1);
}

