


// any variable value not defined is not zero in certora and to assign it 0 we do this
// we make this ghose var persistent because formalverification still randomly sets value to -1 etc
persistent ghost mathint listingsUpdatesCounter {
    init_state axiom listingsUpdatesCounter == 0;
}

persistent ghost mathint log4Counter {
    init_state axiom log4Counter == 0;
}

//the way we read mapping and third para is struct so we just write one var if it get updated were good
hook Sstore s_listings[KEY address nftAddress][KEY uint256 tokenId].price uint256 price {
    listingsUpdatesCounter = listingsUpdatesCounter + 1;
}

hook LOG4(uint offset, uint length, bytes32 t1, bytes32 t2, bytes32 t3, bytes32 t4) {
    log4Counter = log4Counter + 1;
}



invariant check_afterMappingEventGetsEmitted() 
    listingsUpdatesCounter <= log4Counter;