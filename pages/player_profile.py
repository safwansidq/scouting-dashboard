#importing necessary modules
import streamlit as st
from utils.data_processor import prepare_report
import plotly.graph_objects as go

#processing player data into df
df = prepare_report()
df = df.sort_values('Player')
df['label'] = df['Player'] + '(' + df['Squad'] + ')'


st.title('Player Analysis')

#choosing a player for analysis
chosen_player_analysis = st.selectbox('Pick your player: ', df['label'], index=None )


if chosen_player_analysis:
    player_row = df[df['label'] == chosen_player_analysis]
    st.dataframe(player_row[['Player', 'Squad','overall_percentile', 'PrimaryPos', 'npxG_per90_pct','xA_per90_pct', 'PrgP_per90_pct' ]], hide_index=True)
    
    #take the chosen player's single row as a Series
    player = player_row.iloc[0]
    
    # 2. make a list of readable metric names
    chosen_metric_name = ['Non-Penalty Expected Goals per 90', 'Expected Assists per 90', 'Progressive Passes per 90']
    # 3. make a list of the player's three percentile values
    chosen_player_metric = [player['npxG_per90_pct'], player['xA_per90_pct'], player['PrgP_per90_pct']]

    # repeat the first item at the end of both lists so the outline closes
    chosen_metric_name = chosen_metric_name + chosen_metric_name[:1]
    chosen_player_metric = chosen_player_metric + chosen_player_metric[:1]

    # 4. create a radar chart with those two lists
    shape = go.Scatterpolar(r=chosen_player_metric, theta=chosen_metric_name, fill='toself')
    fig = go.Figure(shape)

    # 5. fix the scale from 0 to 100
    #dict(range=[0, 100]) is the same thing as {'range': [0, 100]}
    fig.update_layout(
        polar = dict(
            radialaxis=dict(range=[0, 100])
        )
    )
    # 6. show the chart on the page
    st.plotly_chart(fig)
    