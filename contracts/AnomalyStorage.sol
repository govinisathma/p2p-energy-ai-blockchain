// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract AnomalyStorage {

    struct AnomalyRecord {
        uint256 timestamp;
        string houseId;
        int256 anomalyScore;
        address reporter;
    }

    AnomalyRecord[] public anomalies;

    event AnomalyStored(
        uint256 timestamp,
        string houseId,
        int256 anomalyScore,
        address reporter
    );

    function storeAnomaly(
        uint256 _timestamp,
        string memory _houseId,
        int256 _anomalyScore
    ) public {

        require(
            bytes(_houseId).length > 0,
            "Invalid house ID"
        );

        anomalies.push(
            AnomalyRecord(
                _timestamp,
                _houseId,
                _anomalyScore,
                msg.sender
            )
        );

        emit AnomalyStored(
            _timestamp,
            _houseId,
            _anomalyScore,
            msg.sender
        );
    }

    function getCount()
        public
        view
        returns (uint256)
    {
        return anomalies.length;
    }

    function getAnomaly(
        uint256 index
    )
        public
        view
        returns (
            uint256,
            string memory,
            int256,
            address
        )
    {
        require(
            index < anomalies.length,
            "Index out of bounds"
        );

        AnomalyRecord memory a =
            anomalies[index];

        return (
            a.timestamp,
            a.houseId,
            a.anomalyScore,
            a.reporter
        );
    }
}