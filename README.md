# Smart poidh
Fund and manage [poidh](https://poidh.xyz) bounties from an EIP-7702 smart account. No contract changes, backend, relayer, module or custody.

Live: https://poidhfrontend.vercel.app/
Built for [poidh bounty 1608](https://poidh.xyz/base/bounty/1608).

## Why EIP-7702
PoidhV3 requires `msg.sender == tx.origin` to create bounties, so Safe and bundled ERC-4337 accounts revert. A proxy adapter would be a contract too, and an EOA proxy would take custody. A 7702-delegated account that sends its own transaction passes the check.

## Architecture
One static `index.html` using viem (bundled as `viem.js`, no script CDN) and EIP-6963.
1. Fetches the draft from IPFS and checks its SHA-256 against the CID.
2. Requires delegation code (`0xef0100…`) and a working `onERC721Received`.
3. Simulates, then sends each call directly to poidh.
4. The winning NFT goes to the issuer, your account. It can optionally be moved to a Safe.

## Features
Demo draft with a free practice run, one-click smart wallet switch-on (EIP-5792 batch, EIP-7702 upgrade), readiness checklist, shareable draft links, vote tally, proof preview, transaction history.

## Supported wallets
Designed for MetaMask Smart Account (EIP-7702). Other 7702 delegations pass if they accept ERC-721 and the wallet sends the transaction from the account itself. Chains: Base, Arbitrum, Ethereum.

## Security and limitations
- You trust your wallet's delegate contract, the poidh contracts, the bundled viem and your RPC.
- Sponsored or relayed transactions change `tx.origin` and revert. You pay gas.
- Safe and ERC-4337 contract accounts cannot create bounties.
- The draft's album tag is off-chain and is not applied.
- Lists show up to 50 bounties and 50 claims each.

## Run and test
`python3 -m http.server 8000`, then open http://localhost:8000.

Browser smoke test (demo flow only, needs Playwright): `python3 test_ui.py`.
Rebuild viem: `npm i viem@2.21.55 esbuild && npx esbuild viem-entry.js --bundle --minify --format=esm --outfile=viem.js`

## One-click lifecycle test
On the App page, connect on Base and press **Run full test**, then **Download transaction links**. It creates, claims, accepts and withdraws with real ETH. The claimant is a temporary key kept in this browser's localStorage, holding only gas and briefly the reward. Clearing site data mid-test loses whatever that key holds.

## End-to-end evidence (Base mainnet)
A full lifecycle run with the app's one-click test. Transaction links are in [EVIDENCE.md](EVIDENCE.md).

- Bounty: https://poidh.xyz/base/bounty/1610
- Smart account (issuer): `0x7e7Ce3ba7C2e9C493b2d692184e771959153e535`
- Create, fund claimant, claim, accept, withdraw: all five completed
- Winning claim NFT #5463 is owned by the smart account
- A second run also completed all five steps: [bounty 1611](https://poidh.xyz/base/bounty/1611), claim NFT #5464 delivered to the same account

The claimant was a temporary test account controlled by the creator, so this is a self-test. It creates a fixed test bounty, not one loaded from a draft URL.
