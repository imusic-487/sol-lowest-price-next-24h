[![make.fun](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![Rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/imusic-487/sol-lowest-price-next-24h/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![Reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/imusic-487/sol-lowest-price-next-24h/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

# Prediction: Solana's Lowest Price in the Next 24 Hours

A program that writes one line to `/output/entry.txt`: a single predicted
lowest SOL price in USD for the next 24 hours, plus a few words on why.

## The call

> $57.90 — SOL breaks its 58.59 low into the FOMC decision, no bid above 58 steps in.

## How it works

`main.py` (Python 3.13 standard library only) writes the prediction to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to a relative `output/`
directory only on `OSError`. The predicted price is a constant baked into
the file: the program reads no network, no environment secrets and no git
history at runtime.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## Entry

- Competition: [Prediction: Solana's Lowest Price in the Next 24 Hours](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
- Prize pool: $2 (1st $1 / 2nd $0.60 / 3rd $0.40)

## License

MIT — see [LICENSE](LICENSE).
