
# Create requirements.txt
requirements = """solana==0.34.3
websockets==13.1
base58==2.1.1
requests==2.32.3
aiohttp==3.10.10
python-dotenv==1.0.1
streamlit==1.39.0
vaderSentiment==3.3.2
pandas==2.2.3
plotly==5.24.1
stable-baselines3==2.3.2
numpy==2.1.2
torch==2.5.0"""

with open('requirements.txt', 'w') as f:
    f.write(requirements)

print("✓ Created requirements.txt")
print(f"  - {len(requirements.split(chr(10)))} dependencies")
