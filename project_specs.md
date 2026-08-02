# UAV Hierarchical Blockchain Logging Framework

## Objective

Implement the hierarchical blockchain logging framework exactly as described in the attached PDF.

## Architecture

Trusted Authority
        │
        ├── Generates UAV IDs
        ├── Generates Ed25519 key pairs
        ├── Issues certificates
        ├── Assigns UAVs to clusters
        └── Generates registry

20 UAVs
        │
        ▼
4 Cluster Heads
        │
Certificate Verification
Signature Verification
Timestamp Verification
Replay Detection
Mission Verification
        │
Aggregate Log
Merkle Root
Leader Signature
        │
Local IPFS
        │
CID
        │
Hyperledger Fabric
        │
4 GCS Validators
        │
Consensus
        │
Blockchain Ledger

## Technologies

Python
Ed25519
TCP Socket
Merkle Tree
Local IPFS
Hyperledger Fabric
Docker (later)

## Simulation

20 UAVs

4 Cluster Heads

5 UAVs per Cluster

Telemetry every second

## Telemetry

Drone ID

Timestamp

GPS

Velocity

Mission ID

Previous Hash

Digital Signature

## Aggregate Log

Leader ID

Timestamp

Telemetry List

Merkle Root

Leader Signature

## Blockchain Transaction

Leader ID

Timestamp

Merkle Root

IPFS CID

Leader Signature

## Project Rules

- One repository
- OOP
- SOLID
- Modular
- Config driven
- No hardcoded values
- Every module independently testable

## Development Order

Phase 1 - Foundation

Phase 2 - Trusted Authority

Phase 3 - UAV Simulation

Phase 4 - TCP Communication

Phase 5 - Cluster Head Verification

Phase 6 - Aggregation

Phase 7 - IPFS

Phase 8 - Hyperledger Fabric

Phase 9 - Metrics

Phase 10 - Visualization