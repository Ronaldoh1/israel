#!/usr/bin/env python3
"""US aid to Egypt from FY1979 (the peace treaty year) to FY2026, converted to October 2026 dollars.
FY1979-FY2018: CRS RL33003 (27 May 2020) appendix, military + economic, historical dollars.
FY2019-FY2026: $1.3 billion a year, the military aid CRS documents as constant since 1987 (economic aid left out: a floor)."""
import csv, os
H = os.path.dirname(__file__)
CPI = {int(r['year']): float(r['annual_avg']) for r in csv.DictReader(open(os.path.join(H, 'cpi_u.csv')))}
TODAY = 337.511
EG = {1979:2588.5,1980:1167.3,1981:1681.2,1982:1967.3,1983:2331.8,1984:2470.6,1985:2468.4,1986:2539.0,1987:2316.9,1988:2174.9,
1989:2269.7,1990:2389.3,1991:2299.8,1992:2234.8,1993:2055.8,1994:1944.3,1995:2317.9,1996:2198.4,1997:2116.1,1998:2136.6,1999:2214.0,
2000:2076.1,2001:1693.4,2002:2347.6,2003:1950.9,2004:2038.4,2005:1790.5,2006:1652.8,2007:2042.6,2008:1609.4,2009:1989.9,2010:1603.1,
2011:1539.3,2012:1392.5,2013:1570.2,2014:179.6,2015:1567.3,2016:1239.2,2017:1475.5,2018:1540.5}
for y in range(2019, 2027): EG[y] = 1300.0
nom = sum(EG.values()); cpi = lambda y: CPI.get(y, CPI[max(CPI)])
today = sum(v * TODAY / cpi(y) for y, v in EG.items())
print(f'Egypt FY1979-FY2026: ${nom/1000:.1f}B at the time, ${today/1000:.1f}B in Oct 2026 dollars')
