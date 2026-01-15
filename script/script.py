import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_path = os.path.join (BASE_DIR, "Farm_Data_150farms.csv")
DATA_DIR = os.path.join(BASE_DIR, "data")
PLOT_DIR = os.path.join(BASE_DIR, "plots")


df = pd.read_csv(CSV_path, index_col="Farms")


pd.set_option('display.expand_frame_repr', False)
pd.set_option('display.max_columns', None)


print("\n DARA INFO.......")  #Overall data info
df.info()

print("\n The First 5  rows.....") #The first 5 rows
print(df.head())

print("\n The Last 5 rows...") #The last five rows
print(df.tail())

print("\n The Missing values...") #missing values
print(df.isnull().sum())


#text_cols = ["crop", "fertilizer", "irrigation"]
#for    col in text_cols:
  #df[col] = df[col].str.strip().str.title()

print("\n The Cleaned data preview...")
print(df.head())

#Total number farmers
print("\n The total number of farmers...:", len(df)) 

#The Overall yield statistics
print("\n Yield Summary...") 
print(df["Yield_t_per_ha"].describe())

print("\n The Core Analysis For:") 

fert_yield = df.groupby("Fertilizer")["Yield_t_per_ha"].mean().sort_values(ascending= False)
print("\n Acerage Yield by Fertilizer;")
print(fert_yield) 

#Plotting:
fert_yield.plot(kind="bar")
plt.title("Average Yield per Hectare by Fertilizer Type: ")
plt.xlabel("Fertilizer")
plt.ylabel("Yield in t/ha")
plt.tight_layout()
plt.show

#Crop comparison:
crop_yield = df.groupby("Crop")["Yield_t_per_ha"].mean().sort_values(ascending= False)
print("\n The Average yield by Crop: ")
print(crop_yield)

#Plotting:
crop_yield.plot(kind="bar")
plt.title("Average Yield per Hectare by Crop")
plt.xlabel("Crop")
plt.ylabel("Yield in t/ha")
plt.tight_layout()
plt.show

#saved cleaned;
df.to_csv(os.path.join(DATA_DIR, "farm_data_cleaned.csv"), index=False)

#saved summary;
     #For Fertilizer Vs Yield:
fert_yield = (df.groupby("Fertilizer")["Yield_t_per_ha"].mean().sort_values(ascending=False))
fert_yield.to_csv(os.path.join(DATA_DIR, "fertilizer_vs_yield_summary.csv"))
    #For Crop Vs Yield:
crop_yield = (df.groupby("Crop")["Yield_t_per_ha"].mean().sort_values(ascending=False))
crop_yield.to_csv(os.path.join(DATA_DIR, "crop_VS_yield_summary.csv"))

#Saved plots;
    #Fertilizer Vs Yield bar chat:
plt.figure()
fert_yield.plot(kind="bar")
plt.xlabel("Fertilizer TYpe")
plt.ylabel("Average Yield (t/ha)")
plt.title("Average Yield by Fertilizer")

plt.savefig(os.path.join(PLOT_DIR, "Fertilizer_VS_Yield.png"), dpi=300, bbox_inches = "tight")
plt.close

    #Crop Vs Yield bar chat:
plt.figure()
crop_yield.plot(kind="bar")
plt.xlabel("CRop")
plt.ylabel("Average Yield (t/ha)")
plt.title("Average Yield by Crop")

plt.savefig(os.path.join(PLOT_DIR, "Crop_Vs_Yield.png"), dpi=300, bbox_inches = "tight")
plt.close()




