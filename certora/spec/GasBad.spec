
// We want to prve here that in contract GasBad anytime mapping gets updated event gets called


/////////////////////////////////////////////////////
////////////// one way to do this ///////////////////
////////////////////////////////////////////////////

// // any variable value not defined is not zero in certora and to assign it 0 we do this
// // we make this ghose var persistent because formalverification still randomly sets value to -1 etc
// persistent ghost mathint listingsUpdatesCounter {
//     init_state axiom listingsUpdatesCounter == 0;
// }

// persistent ghost mathint log4Counter {
//     init_state axiom log4Counter == 0;
// }

// //the way we read mapping and third para is struct so we just write one var if it get updated were good
// hook Sstore s_listings[KEY address nftAddress][KEY uint256 tokenId].price uint256 price {
//     listingsUpdatesCounter = listingsUpdatesCounter + 1;
// }

// hook LOG4(uint offset, uint length, bytes32 t1, bytes32 t2, bytes32 t3, bytes32 t4) {
//     log4Counter = log4Counter + 1;
// }

// invariant check_afterMappingEventGetsEmitted() 
//     listingsUpdatesCounter <= log4Counter;

// in second one we just remove persistent and make fn w dispatcher true and proveragrs true in conf

////////////////////////////////////////////////////////////////////////////
////////////////// second way or better way to do this /////////////////////
////////////////////////////////////////////////////////////////////////////



using GasBadNftMarketplace as gasBadNftMarketplace;
using NftMarketplace as nftMarketplace;


// as we saw the error was in safeTransferFrom values were randomly generated or default havoc
// so we make that fn in methods and make it true dispatcher
// but we make it _. so that everywhere in any contract it uses only this function no randomness
// plus anythime there is .call in code prover could do anything so in .conf file we do
// "prover_args": true so it doesnot reenter this function or make weird calls
methods {
    function _.safeTransferFrom(address,address,uint256) external => DISPATCHER(true);
    function _.onERC721Received(address,address,uint256,bytes) external => DISPATCHER(true);
    function getListing(address nftAddress, uint256 tokenId) external returns (INftMarketplace.Listing) envfree;
    function getProceeds(address seller) external returns uint256 envfree;
}



ghost mathint mappingCounter {
    init_state axiom mappingCounter == 0;
}

ghost mathint eventCounter {
    init_state axiom eventCounter == 0;
}


hook Sstore s_listings[KEY address nftAddress][KEY uint256 tokenId].price uint256 price {
    mappingCounter = mappingCounter + 1;
}


hook LOG4(uint offset, uint length, bytes32 t1, bytes32 t2, bytes32 t3, bytes32 t4) {
    eventCounter = eventCounter + 1;
}


invariant checkMappingEqualsEvent()
mappingCounter <= eventCounter;


// we use this when we want to call same fn from different contracts and in parameter we have method

rule check_callingSameFunctionsResultsSame(method f, method f2) {
    // 1. call the same fns from NftBad and NftMarketplace 2. compare their getters as they are same

    // but we have to still make seperate methods for both but we want them to be same so we do
    require(f.selector == f2.selector);
    // require(gasBadNftMarketplace.getListing.selector == nftMarketplace.getListing.selector);
    // require(gasBadNftMarketplace.getProceeds.selector == nftMarketplace.getProceeds.selector);
    address seller;
    address listingAddr;
    uint256 tokenId;
    env e;
    // as it returns struct and certora is not good as structs which has (price,seller) so we so this
    // because there are two parmeters in struct price,seller so we make diff assumptions for each one
    // although we made getListing and getProceeds envfree we still have to pass env e in 1st parameter
    require(gasBadNftMarketplace.getListing(e,listingAddr,tokenId).price == nftMarketplace.getListing(e,listingAddr,tokenId).price);
    require(gasBadNftMarketplace.getListing(e,listingAddr,tokenId).seller == nftMarketplace.getListing(e,listingAddr,tokenId).seller);
    require(gasBadNftMarketplace.getProceeds(e,seller) == nftMarketplace.getProceeds(e,seller));

    
    calldataarg args;
    // // but this calls like currentContract.f() but we want to call from our 2 contracts gasBads
    // f(e,args)

    gasBadNftMarketplace.f(e,args);
    nftMarketplace.f2(e,args);


    assert(gasBadNftMarketplace.getListing(e,listingAddr,tokenId).price == nftMarketplace.getListing(e,listingAddr,tokenId).price);
    assert(gasBadNftMarketplace.getListing(e,listingAddr,tokenId).seller == nftMarketplace.getListing(e,listingAddr,tokenId).seller);
    assert(gasBadNftMarketplace.getProceeds(e,seller) == nftMarketplace.getProceeds(e,seller));

}