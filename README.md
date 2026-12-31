# Talent without access

**Why Nigeria's growing tech workforce isn't winning its share of global remote work**

A project in Python and Power BI by Richard Uyah.

![Dashboard: the gap](images/dashboard1.png)

**Short version:** Nigeria's share of the world's GitHub developers more than doubled between 2020 and 2026. Its share of online freelancers stayed at about 0.6%. Of the four barriers tested, fixed broadband has the clearest link to online work. Kenya has 22 times as many lines per person.

## What I found
1. **The talent is growing and the work isn't.** Nigerian developer accounts went from about 174,000 to 1.96 million. For every 1% of the world's developers, Nigeria gets 0.8% of the online freelancers. Kenya gets 3.3% and Bangladesh 18.4%.
2. **Official trade figures agree.** From 2020 to 2025 Nigeria's exports of ICT services fell from $163 million to $108 million. Kenya's rose from $567 million to $939 million.
3. **Kenya's lead is mostly in writing.** It has 7.1% of the world's writing freelancers against Nigeria's 1.7%. In software the two are close.
4. **Broadband is the clearest barrier.** Among similar countries, twice the broadband lines goes with about twice the freelancers (likely range 1.7 to 2.5 times).
5. **Scam reputation, payments and power cuts are not proven here.** They may still matter to individual freelancers, but this data can't show it.

## The dashboard
Five pages: the gap, who gets the work instead, what gets in the way, a what-if for broadband, and what would help.

![Who gets the work](images/dashboard2.png)
![What gets in the way](images/dashboard3.png)
![What if](images/dashboard4.png)
![What helps](images/dashboard5.png)

## What would help
| Fix | Barrier | What supports it |
|---|---|---|
| Work hubs with fibre and backup power | Internet and power | The pattern between countries. Not tested as a fix |
| Verified work history that travels with the freelancer | Trust | Agrawal, Lacetera and Lyons (2016): it raises hiring, most of all for workers from poorer countries |
| First-job schemes that help people earn early reviews | Trust | Mill (2011): the country penalty fades as personal reputation grows |
| Better payment routes | Payments | PayPal began paying out in Nigeria through Paga in January 2026. Too recent to judge |

## What is in here
| File | What it does |
|---|---|
| `Talent-Without-Access-Dashboard.zip` | Interactive Power BI dashboard, five pages. Unzip it and open the `.pbip` file in Power BI Desktop. The data is already loaded, so there is no need to refresh |
| `talent_without_access.ipynb` | The full analysis, already run |
| `prepare_dashboard_data.py` | Builds the small tables behind the dashboard |
| `data/` | Source files that can be shared, plus the clean tables |

**To run it yourself:** the freelancer file isn't included because its page gives no licence. Download `monthly_wcd_2024-09-02.txt` from [figshare](https://doi.org/10.6084/m9.figshare.3761562), save it as `data/raw/online_freelancers_monthly.csv`, then run the notebook.

## Sources
- Online Labour Index, Oxford Internet Institute: Kässi, Hadley and Lehdonvirta, [figshare 3761562](https://doi.org/10.6084/m9.figshare.3761562), version of 2 September 2024. Only summary shares are included here.
- [GitHub Innovation Graph](https://github.com/github/innovationgraph), CC0.
- World Bank, [World Development Indicators](https://datacatalog.worldbank.org/search/dataset/0037712), CC BY 4.0, downloaded 31 December 2026. Tables were reshaped.
- World Cybercrime Index, table S5: Bruce, Lusthaus, Kashyap, Phair and Varese (2024), [PLOS ONE](https://doi.org/10.1371/journal.pone.0297312), CC BY.
- PayPal payouts countries, as listed by [getpaidatlas.com](https://getpaidatlas.com/guides/paypal-receive-money-countries), December 2026.
- Agrawal, Lacetera and Lyons (2016), *Journal of International Economics* 103. Mill (2011), [Hiring and Learning in Online Global Labor Markets](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1957962).

None of these organisations has endorsed this project.

## Limits
- This compares countries. A link is not proof of a cause.
- The freelancer index covers a few large platforms and stops in August 2024. It counts workers, not pay or rejections.
- GitHub accounts show interest in software, not skill or a job.
- The scam ranking is the opinion of 92 experts. The PayPal list is from 2026.
- The what-if page is a thinking tool, not a forecast.
- Still missing: Nigerian freelancers' own experience of being turned down or not paid because of where they live.
