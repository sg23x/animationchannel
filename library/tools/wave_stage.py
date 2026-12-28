"""How far is a title wave? One place for the limits, used by step.py (28 December 2026, "hop on the trends early").
Numbers from W.check in wave_scan.js: channels under 50,000 subscribers with a film over 100,000 views in 7 days, age of the first of them in days,
films over 5 million, uploads of the last 24 hours. The limits come from ten sentences measured on ONE day: correct them with our own results."""
WHAT={'SEED':'one big film, no small channel has proved it yet','EARLY':'two to seven small channels, the first at most a week ago, no giant','OPEN':'an older sentence that still works and that few people make',
 'MIDDLE':'a giant is in it or it is older','LATE':'everybody makes it'}
def stage(c):
    n,first,giants,up=c['small_hits_7_days'],c['first_small_hit_days'],c['giants'],c['uploads_24h']
    if n<2: return 'SEED'
    if up>25 or n>7: return 'LATE'
    if first is not None and first<=7 and not giants: return 'EARLY'
    if up<=12 and not giants: return 'OPEN'
    return 'MIDDLE'
