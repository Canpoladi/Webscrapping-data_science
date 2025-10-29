import plotly.express as px
import pandas as pd
import statsmodels as sm
from scipy import stats
# Örnek: DataFrame'in adını df varsayalım
# ve içinde 'gelir' ve 'sernisin_sayi' kolonları var

## sernisin 
sernisin_df = pd.read_csv("C:\\Users\\Elista\\Desktop\\ALAS ACADEMY_DATA SCIENCE\\data analitika proyekt\\neqliyyat_sernisin.csv")
sernisin_df.drop(index = 15, axis = 0, inplace = True)

# setir-sutun yerlerini deyisir
sernisin_df = sernisin_df.set_index("Göstərici").T.reset_index()
sernisin_df.rename(columns={"index": "İl"}, inplace=True)

sernisin_df.columns = sernisin_df.columns.str.lower()


# ile gore artan sirada duzmek ucun
sernisin_df = sernisin_df.sort_values(by='i̇l', ascending=True)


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


# avtobus neqliyyati novu zure sernisin sayi ve gelir

fig = px.scatter(
   
    x=sernisin_df['bütün əlaqə növləri üzrə-cəmi (min sərnişin)'],  
    y=gelir_df['cəmi (min manat)'],         
    title='Gəlir ilə Sərnişin Sayı arasında  əlaqə',
    trendline='ols'      # İsteğe bağlı: doğrusal regresyon çizgisi ekler

)

fig.update_xaxes(title='Sərnişin Sayı (min sərnişin)')
fig.update_yaxes(title='Gəlir (min manat)')
fig.update_layout(
    template="plotly_white",
    legend=dict(x=1, y=1),
    width=950,
    height=500
)

fig.show()

# outlier yoxlamaq ucun
gelir_box = px.box(avtobus, y='gəlir').show()
sernisin_box = px.box(avtobus, y='sərnişin sayı').show()



# gelir korrelyasiya analizi
spearman_rho, spearman_p = stats.spearmanr(sernisin_df['bütün əlaqə növləri üzrə-cəmi (min sərnişin)'], gelir_df['cəmi (min manat)'])
print(f"Spearman rho: {spearman_rho:.3f}")
print(f"p-value: {spearman_p:.4f}")


# gelir pie chart
gelir_df["i̇l"] = gelir_df["i̇l"].astype(int)

novler = []
gelirler = []
for col in gelir_df.drop("avtomobil (min manat)", axis=1).columns[2:8]:
    nov_gelir = gelir_df[col].sum()
    novler.append(col)
    gelirler.append(nov_gelir)

df2 = pd.DataFrame(
    {"Nəqliyyat növləri" : novler,
     "Gəlir" : gelirler

    }
)

gelir_pie = px.pie(
    df3,
    names='Nəqliyyat növləri',
    values="Sərnişin sayları",
    title='Sərnişin daşınmasının paylanması',
    color_discrete_sequence=px.colors.qualitative.Safe
)
gelir_pie.update_layout(
    template="plotly_white",
    legend=dict(x=0.8, y=1),
    width=700,
    height=400
    
)
gelir_pie.show()


# sernisin dasinmasi pie chart
sernisin_df["i̇l"] = sernisin_df["i̇l"].astype(int)
novler_cemi = pd.DataFrame()
novler_cemi['i̇l'] = sernisin_df['i̇l']
novler_cemi["avtobus (min sərnişin)"] = sernisin_df.iloc[:, 3] + sernisin_df.iloc[:, 8] + sernisin_df.iloc[:, 11]
novler_cemi["dəmir yolu (min sərnişin)"] =sernisin_df.iloc[:, 4] + sernisin_df.iloc[:, 9]
novler_cemi["dəniz (min sərnişin)"] =sernisin_df["dəniz (min sərnişin)"]
novler_cemi["hava (min sərnişin)"] = sernisin_df["hava (min sərnişin)"]

novler_cemi.columns
novler_cemi = pd.concat([novler_cemi, sernisin_df.iloc[:, -4:-2]], axis = 1)

novler = []
sernisin_saylari = []
for col in novler_cemi.columns[1:7]:
    nov_sernisin = novler_cemi[col].sum()
    novler.append(col)
    sernisin_saylari.append(nov_sernisin)

df3 = pd.DataFrame(
    {"Nəqliyyat növləri" : novler,
     "Sərnişin sayları" : sernisin_saylari

    }
)


'''for col in novler_cemi.columns:
    start_val = novler_cemi[col][novler_cemi["i̇l"] ==2002].values[0]
    end_val = novler_cemi[col][novler_cemi["i̇l"] == 2019].values[0]
    artim = ((end_val - start_val) / start_val)
   
    print(col, artim)

start_val = novler_cemi['avtobus (min sərnişin)'][novler_cemi["i̇l"] == 2002].values[0]
end_val = novler_cemi['avtobus (min sərnişin)'][novler_cemi["i̇l"] == 2022].values[0]
artim = ((end_val - start_val) / start_val)
artim


novler_cemi '''