// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "@openzeppelin/contracts/utils/cryptography/ECDSA.sol";


contract TradeStorage {

    using ECDSA for bytes32;

    struct Trade {
        uint256 timestamp;
        address seller;
        address buyer;
        uint256 quantity;
        uint256 price;
        bytes sellerSignature;
        bytes buyerSignature;
    }

    Trade[] public trades;

    event TradeStored(
        uint256 indexed tradeId,
        uint256 timestamp,
        address seller,
        address buyer,
        uint256 quantity,
        uint256 price
    );

    function storeTrade(
        uint256 _timestamp,
        address _seller,
        address _buyer,
        uint256 _quantity,
        uint256 _price,
        bytes calldata _sellerSignature,
        bytes calldata _buyerSignature
    ) external {

        require(_seller != address(0), "Invalid seller");
        require(_buyer != address(0), "Invalid buyer");
        require(_quantity > 0, "Invalid quantity");
        require(_price > 0, "Invalid price");

        // 1. Create message hash
        bytes32 messageHash = keccak256(
            abi.encodePacked(
                _timestamp,
                _seller,
                _buyer,
                _quantity,
                _price
            )
        );

        // 2. Convert to Ethereum signed message hash (SAFE STANDARD WAY)
        bytes32 ethSignedHash = messageHash.toEthSignedMessageHash();

        // 3. Recover signers
        address recoveredSeller = ethSignedHash.recover(_sellerSignature);
        address recoveredBuyer = ethSignedHash.recover(_buyerSignature);

        require(recoveredSeller == _seller, "Seller signature invalid");
        require(recoveredBuyer == _buyer, "Buyer signature invalid");

        // 4. Store trade
        trades.push(
            Trade(
                _timestamp,
                _seller,
                _buyer,
                _quantity,
                _price,
                _sellerSignature,
                _buyerSignature
            )
        );

        emit TradeStored(
            trades.length - 1,
            _timestamp,
            _seller,
            _buyer,
            _quantity,
            _price
        );
    }

    function getTradeCount() external view returns (uint256) {
        return trades.length;
    }

    function getTrade(uint256 index)
        external
        view
        returns (uint256, address, address, uint256, uint256)
    {
        Trade memory t = trades[index];
        return (t.timestamp, t.seller, t.buyer, t.quantity, t.price);
    }
}