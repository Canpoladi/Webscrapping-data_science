import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

# trend analizi ucun funkisya
def line_chart(data):
    colors = ["blue", "orange", "red",  "green", "darkcyan"]
    for i in range(1, len(data.columns)):
        fig = px.line( 
                    data,
                    x = data.iloc[:, 0],
                    y = data.iloc[:, i],
                    color_discrete_sequence= [colors[i-1]]
    )
        fig.update_xaxes( 
                  
                    tickmode = "linear",
                    dtick=1,
                    tick0=data.iloc[:, 0].min() ,
                    tickangle=-45
)
        fig.update_layout(
        template = 'plotly_white',
        title_font_size = 20,
        title_x = 0.5,
        title=f'"{data.columns[i].split("(")[0].strip()}" əlaqə növü üzrə sərnişin daşınması statistikası',

)

        fig.show()

# bar qrafik ucun funksiya
def bar_chart(data):
    data_melted = data.melt(id_vars='i̇l', var_name="Nəqliyyat növü", value_name="Sərnişin daşınması")

    fig = px.bar(
    data_melted,
    x='i̇l',
    y="Sərnişin daşınması",
    color="Nəqliyyat növü",
    barmode="group",  
    title="İllərə görə nəqliyyat növləri üzrə sərnişin daşınması"
)

    fig.update_layout(template="plotly_white",
    bargap=0.3,       
    bargroupgap=0.08
)
    
    return fig



### sernisin 
sernisin_df = pd.read_csv("C:\\Users\\Elista\\Desktop\\ALAS ACADEMY_DATA SCIENCE\\data analitika proyekt\\neqliyyat_sernisin.csv")
sernisin_df.drop(index = 15, axis = 0, inplace = True)

# setir-sutun yerlerini deyisir
sernisin_df = sernisin_df.set_index("Göstərici").T.reset_index()
sernisin_df.rename(columns={"index": "İl"}, inplace=True)

sernisin_df.columns = sernisin_df.columns.str.lower()


# ile gore artan sirada duzmek ucun
sernisin_df = sernisin_df.sort_values(by='i̇l', ascending=True)




# seherlerarasi
# seherlerarasi ucunn neqliyyat novleri uzrə sərnisin dasinmasinin illere gore  deyişimi
line_chart(sernisin_df.iloc[:, [0, 3, 4,5,6]]).show()

# seherlerarasi ucun illere gore neqliyyat novu uzre sernisin dasinmasi 
bar_chart(sernisin_df.iloc[:,[ 0, 3, 4, 5, 6]]).show()


# seheretrafi
# seheretrafi ucunn neqliyyat novleri uzrə sərnisin dasinmasinin illere gore  deyişimi
line_chart(sernisin_df.iloc[:, [0, 8, 9]]).show()

# seheretrafi ucun illere gore neqliyyat novu uzre sernisin dasinmasi 
bar_chart(sernisin_df.iloc[:,[ 0, 8, 9]]).show()


# seherdaxili
# seerdaxili ucunn neqliyyat novleri uzrə sərnisin dasinmasinin illere gore  deyişimi
line_chart(sernisin_df.iloc[:, [0, 11, 12, 13, 14, 15]]).show()

# seherdaxili ucun illere gore neqliyyat novu uzre sernisin dasinmasi 
bar_chart(sernisin_df.iloc[:,[ 0,11, 12, 13, 14, 15]]).show()


# seherlerarasi, dseheretrafi ve seherdaxili kateqoriyalarina gore sernisin dasinmasi statistikasi
data_melted =sernisin_df.iloc[:, [0,2,7,10]].melt(id_vars="i̇l", var_name="Kateqoriyalar", value_name="Sərnişin daşınması")


fig = px.bar(
         data_melted,
         x="i̇l",
         y="Sərnişin daşınması",
         color="Kateqoriyalar",
         barmode="group",  
         title="İllər üzrə kateqoriyalara görə sərnişin daşınması"
)

fig.update_layout(  
    template="plotly_white",
    bargap=0.4,       
    bargroupgap=0.08  
)
fig.show()


### gelir #######
gelir_df = pd.read_csv("C:\\Users\\Elista\\Desktop\\ALAS ACADEMY_DATA SCIENCE\\data analitika proyekt\\gelir.csv")
gelir_df.drop(index = 10, axis = 0, inplace = True)
gelir_df.drop(gelir_df.columns[1], axis=1, inplace = True)

# setir-sutun yerlerini deyisir
gelir_df = gelir_df.set_index("Göstərici").T.reset_index()
gelir_df.rename(columns={"index": "İl"}, inplace=True)

gelir_df.columns = gelir_df.columns.str.lower()

# ile gore gelirleri artan sirada siralamaq ucun
gelir_df = gelir_df.sort_values(by='i̇l', ascending=True)
gelir_df

# neqliyyat novlerine gore umumi sernisin daisnmasi (seheretrafi + seherdaxili + seherlerarasi)
novler_cemi = pd.DataFrame()
novler_cemi['i̇l'] = sernisin_df['i̇l']
novler_cemi["avtobus (min sərnişin)"] = sernisin_df.iloc[:, 3] + sernisin_df.iloc[:, 8] + sernisin_df.iloc[:, 11]
novler_cemi["dəmir yolu (min sərnişin)"] =sernisin_df.iloc[:, 4] + sernisin_df.iloc[:, 9]
novler_cemi["dəniz (min sərnişin)"] =sernisin_df["dəniz (min sərnişin)"]
novler_cemi["hava (min sərnişin)"] = sernisin_df["hava (min sərnişin)"]


novler_cemi = pd.concat([novler_cemi, sernisin_df.iloc[:, -4:-2]], axis = 1)

# sernisin dasinmasinin neqliyyat novlerine gore bar qrafikini qurur
gelir_bar = bar_chart(novler_cemi)
# hemin qrafike gelir qrafikini line chart olaraq elave edir
for col in gelir_df.drop("avtomobil (min manat)", axis=1).columns[2:8]:
    gelir_bar.add_trace(go.Scatter(
        x=gelir_df['i̇l'],
        y=gelir_df[col],
         name=col + " (gəlir)",
        mode='lines+markers',
        yaxis='y2' 
 ))


gelir_bar.update_layout(
    
    title='İllərə görə sərnişin sayı və gəlir',
    xaxis=dict(title='İl'),
    yaxis=dict(title='Sərnişin sayı (min)'),
    yaxis2=dict(title=None, overlaying='y', side='right'),
    barmode='group',
    template='plotly_white',
     legend=dict(x=1.3, y=1)
    
)


gelir_bar.show()




gelir_per_sernisin_avtobus = []
gelir_per_sernisin_metro = []

for year in gelir_df["i̇l"]:
    gelir_avtobus = gelir_df.loc[gelir_df["i̇l"] == year, "avtobus (min manat)"].values[0]
    sernisin_avtobus = float(sernisin_df.loc[sernisin_df["i̇l"] == year, "avtobus (min sərnişin)"].sum().sum())
    gelir_metro = gelir_df.loc[gelir_df["i̇l"] == year, "metro (min manat)"].values[0]
    sernisin_metro = sernisin_df.loc[sernisin_df["i̇l"] == year, "metro (min sərnişin)"].values[0]
    
    gelir_per_sernisin_avtobus.append(gelir_avtobus / sernisin_avtobus)
    gelir_per_sernisin_metro.append(gelir_metro / sernisin_metro)

artim_avtobus = gelir_df["avtobus (min manat)"] / gelir_df["avtobus (min manat)"].shift(1)
artim_metro = gelir_df["metro (min manat)"] / gelir_df["metro (min manat)"].shift(1)

artim_avtobus = artim_avtobus.fillna(0)  # ilk il üçün 0
artim_metro = artim_metro.fillna(0)

df = pd.DataFrame({
    'i̇l': gelir_df["i̇l"],
    "gelir_per_sernisin_avtobus": gelir_per_sernisin_avtobus,
    "gelir_per_sernisin_metro": gelir_per_sernisin_metro,
    "artim_avtobus": artim_avtobus,
    "artim_metro": artim_metro
})


df = df.sort_values(by='il', ascending=True)



fig = go.Figure()

# Avtobus – bar
fig.add_trace(go.Bar(
    x=df["i̇l"],
    y=df["gelir_per_sernisin_avtobus"],
    name="Gəlir / Sərnişin (Avtobus)",
    yaxis="y1"
))

# Metro – bar
fig.add_trace(go.Bar(
    x=df["i̇l"],
    y=df["gelir_per_sernisin_metro"],
    name="Gəlir / Sərnişin (Metro)",
    yaxis="y1"
))

# Artım (Avtobus) – line
fig.add_trace(go.Scatter(
    x=df["i̇l"],
    y=df["artim_avtobus"],
    name="Artım (Avtobus)",
    mode="lines+markers",
    yaxis="y2"
))

# Artım (Metro) – line
fig.add_trace(go.Scatter(
    x=df["i̇l"],
    y=df["artim_metro"],
    name="Artım (Metro)",
    mode="lines+markers",
    yaxis="y2"
))

# Layout – iki y oxu
fig.update_layout(
    xaxis=dict(title="İl"),
    yaxis=dict(title="Sərnişin başına düşən gəlir(manat)", side="left"),
    yaxis2=dict(title="Artma nisbəti", overlaying="y", side="right"),
    barmode="group",
    template="plotly_white",
    legend=dict(x=1, y=1),
    width=950,
    height=500
)

fig.show()




