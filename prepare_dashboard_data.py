"""Builds the small tables behind the Power BI dashboard.
Run the notebook first: it creates data/clean. Then run this from the project folder."""
import os
import numpy as np
import pandas as pd

O = 'data/dashboard/'; os.makedirs(O, exist_ok=True); R = 'data/raw/'; C = 'data/clean/'
# The sources spell some countries differently
fix={'Bahamas':'Bahamas, The','Brunei':'Brunei Darussalam','Cape Verde':'Cabo Verde','Congo':'Congo, Rep.',"Cote D'Ivoire":"Cote d'Ivoire",'Ivory Coast':"Cote d'Ivoire",'Czech Republic':'Czechia','Egypt':'Egypt, Arab Rep.','Gambia':'Gambia, The','Hong Kong':'Hong Kong SAR, China','Iran':'Iran, Islamic Rep.','Kyrgyzstan':'Kyrgyz Republic','Laos':'Lao PDR','Macao':'Macao SAR, China','Macau':'Macao SAR, China','Macedonia':'North Macedonia','Palestine':'West Bank and Gaza','Puerto Rico':'Puerto Rico (US)','Republic of Korea':'Korea, Rep.','South Korea':'Korea, Rep.','Russia':'Russian Federation','Saint Lucia':'St. Lucia','Sint Maarten':'Sint Maarten (Dutch part)','Slovakia':'Slovak Republic','Somalia':'Somalia, Fed. Rep.','Swaziland':'Eswatini','Turkey':'Turkiye','Venezuela':'Venezuela, RB','Vietnam':'Viet Nam','Virgin Islands U.S.':'Virgin Islands (U.S.)','Yemen':'Yemen, Rep.','North Korea':"Korea, Dem. People's Rep.",'UAE':'United Arab Emirates','UK':'United Kingdom','USA':'United States'}
peers={'NGA':'Nigeria','KEN':'Kenya','GHA':'Ghana','ZAF':'South Africa','EGY':'Egypt','IND':'India','PAK':'Pakistan','BGD':'Bangladesh','PHL':'Philippines'}
wbn={'Egypt':'Egypt, Arab Rep.'};iso2=dict(NGA='NG',KEN='KE',GHA='GH',ZAF='ZA',EGY='EG',IND='IN',PAK='PK',BGD='BD',PHL='PH')
ws=pd.read_csv(C+'freelance_share.csv',parse_dates=['month']);ds=pd.read_csv(C+'developer_share.csv',parse_dates=['date'],keep_default_na=False);ds['share_pct']=ds.share_pct.astype(float)
W=ws.pivot(index='month',columns='country',values='share_pct');D=ds.pivot(index='date',columns='iso2',values='share_pct')
cn=pd.read_csv(C+'countries.csv');cn.loc[cn.iso3=='EGY','country']='Egypt'
rows=[];pr=[]
dv=pd.read_csv(R+'github_developers.csv',keep_default_na=False)
for i,n in peers.items():
    w=W[wbn.get(n,n)].resample('QS').mean();w=w[w.index>='2020-01-01'];d=D[iso2[i]]
    for q in sorted(set(w.index)|set(d.index)):rows.append((n,q.date(),round(d.get(q),4) if q in d.index else '',round(w.get(q),4) if q in w.index else ''))
    win=pd.date_range('2023-07-01','2024-04-01',freq='QS');g=dv[dv.iso2_code==iso2[i]].sort_values(['year','quarter']).developers
    r=cn[cn.iso3==i].iloc[0]
    pr.append((n,round(w[win].mean()/d[win].mean(),3),int(g.iloc[0]),int(g.iloc[-1]),round(w[win].mean(),3),round(d[win].mean(),3),round(r.freelancers_per_100k,1),r.broadband_per_100,r.population))
pd.DataFrame(rows,columns=['country','quarter','dev_share','work_share']).to_csv(O+'trend.csv',index=False)
p=pd.DataFrame(pr,columns=['country','score','dev_first','dev_last','work_share','dev_share','per100k','broadband','population']);p.to_csv(O+'peers.csv',index=False);print(p.to_string())
w=pd.read_csv(R+'online_freelancers_monthly.csv',parse_dates=['timestamp']);w['country']=w.country.replace(fix);w['year']=w.timestamp.dt.year;w=w[w.year>=2020]
a=w.groupby(['year','occupation','country']).num_workers.sum();s=(a/a.groupby(level=[0,1]).transform('sum')*100).reset_index()
s['country']=s.country.replace({'Egypt, Arab Rep.':'Egypt'});s=s[s.country.isin(peers.values())]
sh={'Clerical and data entry':'Data entry','Creative and multimedia':'Creative','Professional services':'Professional','Sales and marketing support':'Sales and marketing','Software development and technology':'Software','Writing and translation':'Writing'}
s['occupation']=s.occupation.map(sh);s['num_workers']=s.num_workers.round(4);s.columns=['year','type','country','share'];s.to_csv(O+'work_types.csv',index=False)
print(s[(s.year==2024)&s.country.isin(['Nigeria','Kenya'])].pivot(index='type',columns='country',values='share').round(2),s[(s.year==2020)&(s.country=='Nigeria')][['type','share']])
e=pd.read_csv(R+'worldbank_barriers.csv');e=e[(e.kind=='series')&(e.indicator=='BX.GSR.CCIS.CD')&e.iso3.isin(peers)&(e.year>=2018)];e['country']=e.iso3.map(peers);e['value']=(e.value/1e6).round(1);e[['country','year','value']].to_csv(O+'exports.csv',index=False)
sc=cn.dropna(subset=['freelancers_per_100k','broadband_per_100']);sc=sc[(sc.population>1e6)&(sc.freelancers_per_100k>0)][['country','region','broadband_per_100','freelancers_per_100k']];sc=sc.assign(log_b=np.log10(sc.broadband_per_100.clip(lower=.01)).round(3),log_f=np.log10(sc.freelancers_per_100k).round(3));sc.to_csv(O+'all_countries.csv',index=False);print(len(sc))
b=[]
for i,n in peers.items():
    r=cn[cn.iso3==i].iloc[0]
    for k,v in(('Broadband',r.broadband_per_100),('Power cuts',r.firms_with_outages_pct),('Payments',r.paypal_receive),('Scam reputation',r.scam_score)):b.append((n,k,round(v,2)))
pd.DataFrame(b,columns=['country','barrier','value']).to_csv(O+'barrier_values.csv',index=False)
