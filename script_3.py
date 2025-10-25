
# Create .env template
env_template = """# Solana Wallet Private Key (Base58 format from Phantom)
# Get from: Phantom Wallet → Settings → Show Secret Recovery Phrase → Export as Base58
WALLET_PRIVATE_KEY=your_base58_private_key_here

# X/Twitter API Bearer Token
# Get from: https://developer.x.com → Create App → Keys and Tokens → Bearer Token
X_API_KEY=your_bearer_token_here

# Optional: Uncomment for mainnet
# RPC_URL=https://api.mainnet-beta.solana.com"""

with open('env_template.txt', 'w') as f:
    f.write(env_template)

print("✓ Created .env template")
print("  - Instructions included for getting keys")
