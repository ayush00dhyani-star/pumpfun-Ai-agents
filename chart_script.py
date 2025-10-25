import plotly.graph_objects as go
import plotly.express as px
import numpy as np

# Define the nodes with their positions and properties
nodes = [
    {"id": 1, "label": "New Token Mint<br>(Pump.fun)", "x": 0, "y": 7, "color": "#DB4545", "level": "Trigger"},
    
    # Data Collection layer (level 2)
    {"id": 2, "label": "DexScreener API<br>(Price/Liquidity)", "x": -2, "y": 6, "color": "#1FB8CD", "level": "Data Sources"},
    {"id": 3, "label": "X/Twitter API<br>(Sentiment)", "x": 0, "y": 6, "color": "#1FB8CD", "level": "Data Sources"},
    {"id": 4, "label": "Solscan API<br>(Rug Detection)", "x": 2, "y": 6, "color": "#1FB8CD", "level": "Data Sources"},
    
    # Processing layer (level 3)
    {"id": 5, "label": "Data Fusion<br>Engine", "x": 0, "y": 5, "color": "#D2BA4C", "level": "Processing"},
    
    # Agent layer (level 4)
    {"id": 6, "label": "Grok<br>(Aggressive)", "x": -1.5, "y": 4, "color": "#2E8B57", "level": "AI Agents"},
    {"id": 7, "label": "Claude<br>(Conservative)", "x": -0.5, "y": 4, "color": "#2E8B57", "level": "AI Agents"},
    {"id": 8, "label": "GPT-5<br>(Volume)", "x": 0.5, "y": 4, "color": "#2E8B57", "level": "AI Agents"},
    {"id": 9, "label": "RL-Agent<br>(PPO)", "x": 1.5, "y": 4, "color": "#2E8B57", "level": "AI Agents"},
    
    # Decision layer (level 5)
    {"id": 10, "label": "Risk Management<br>& Analysis", "x": 0, "y": 3, "color": "#964325", "level": "Decision"},
    
    # Execution layer (level 6)
    {"id": 11, "label": "Jupiter Swap API<br>(Execution)", "x": 0, "y": 2, "color": "#964325", "level": "Execution"},
    
    # Storage/Output layer (level 7)
    {"id": 12, "label": "SQLite Database<br>(Trade Logs)", "x": -1, "y": 1, "color": "#944454", "level": "Storage/Output"},
    {"id": 13, "label": "Streamlit Dashboard<br>(Visualization)", "x": 1, "y": 1, "color": "#944454", "level": "Storage/Output"}
]

# Define the edges (connections between nodes)
edges = [
    (1, 2), (1, 3), (1, 4),  # Trigger to data sources
    (2, 5), (3, 5), (4, 5),  # Data sources to processing
    (5, 6), (5, 7), (5, 8), (5, 9),  # Processing to agents
    (6, 10), (7, 10), (8, 10), (9, 10),  # Agents to decision
    (10, 11),  # Decision to execution
    (11, 12), (11, 13)  # Execution to storage/output
]

# Create the figure
fig = go.Figure()

# Add edges as lines
for edge in edges:
    from_node = next(n for n in nodes if n["id"] == edge[0])
    to_node = next(n for n in nodes if n["id"] == edge[1])
    
    fig.add_trace(go.Scatter(
        x=[from_node["x"], to_node["x"]],
        y=[from_node["y"], to_node["y"]],
        mode='lines',
        line=dict(color='#333333', width=2),
        hoverinfo='none',
        showlegend=False
    ))

# Add nodes as scatter points with boxes
for node in nodes:
    fig.add_trace(go.Scatter(
        x=[node["x"]],
        y=[node["y"]],
        mode='markers+text',
        marker=dict(
            size=80,
            color=node["color"],
            line=dict(width=2, color='#333333'),
            symbol='square'
        ),
        text=node["label"],
        textposition="middle center",
        textfont=dict(size=10, color='white' if node["color"] != '#D2BA4C' else 'black'),
        name=node["level"],
        showlegend=False,
        hoverinfo='text',
        hovertext=f"{node['level']}: {node['label'].replace('<br>', ' ')}"
    ))

# Create legend manually by adding invisible traces for each category
legend_items = [
    {"name": "Trigger", "color": "#DB4545"},
    {"name": "Data Sources", "color": "#1FB8CD"},
    {"name": "Processing", "color": "#D2BA4C"},
    {"name": "AI Agents", "color": "#2E8B57"},
    {"name": "Decision", "color": "#964325"},
    {"name": "Execution", "color": "#964325"},
    {"name": "Storage/Output", "color": "#944454"}
]

for item in legend_items:
    fig.add_trace(go.Scatter(
        x=[None], y=[None],
        mode='markers',
        marker=dict(size=12, color=item["color"], symbol='square'),
        name=item["name"],
        showlegend=True
    ))

# Update layout
fig.update_layout(
    title="Pump.fun AI Trading Bot Architecture",
    xaxis=dict(
        showgrid=False,
        showticklabels=False,
        zeroline=False,
        range=[-3, 3]
    ),
    yaxis=dict(
        showgrid=False,
        showticklabels=False,
        zeroline=False,
        range=[0, 8]
    ),
    plot_bgcolor='white',
    legend=dict(
        orientation='h',
        yanchor='bottom',
        y=1.05,
        xanchor='center',
        x=0.5
    ),
    hoverlabel=dict(
        bgcolor="white",
        font_size=12,
        font_family="Arial"
    )
)

# Save the chart
fig.write_image("pump_fun_architecture.png")
fig.write_image("pump_fun_architecture.svg", format="svg")

print("Flowchart created successfully as both PNG and SVG files")