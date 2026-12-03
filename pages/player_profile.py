#importing necessary modules
import streamlit as st
from utils.data_processor import prepare_report

#processing player data into df
df = prepare_report()
df = df.sort_values('Player')
df['label'] = df['player'] + '(' + df['Squad'] + ')'


st.title('Player Analysis')

#choosing a player for analysis
chosen_player_analysis = st.selectbox('Pick your player: ', df['Player'] + '(' + df['Squad'] + ')', index=None )

#take the chosen player's single row as a Series
if chosen_player_analysis:
    player_row = df[df['label'] == chosen_player_analysis]
    st.dataframe(player_row[['Player', 'Squad','overall_percentile', 'PrimaryPos', 'npxG_per90_pct','xA_per90_pct', 'PrgP_per90_pct' ]], hide_index=True)

# 2. make a list of readable metric names
# 3. make a list of the player's three percentile values
# 4. create a radar chart with those two lists
# 5. fix the scale from 0 to 100
# 6. show the chart on the page