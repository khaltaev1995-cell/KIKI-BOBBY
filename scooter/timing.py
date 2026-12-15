"""Chapter times are local seconds. The voice envelope is also the jaw track."""
from math import sin,pi
from characters import clamp

TITLES=['The loudest bell','A sail on wheels','Flying puppy','Butterfly sneeze',
        'The wrong finish','A loose knot','Turn around','Just out of reach',
        'One more trick','A heart returned','Four across','A prize for everybody']

# Voice key, duration and fundamental at the start, peak, turning point and tail.
LINES={
 'chirp':(.32,(425,706,660,467)), 'tease':(.67,(362,566,730,425)),
 'oops':(.53,(417,860,590,331)), 'ask':(.58,(319,438,449,668)),
 'purr':(.84,(330,424,374,281)), 'cheer':(.65,(462,683,850,623)),
 'call':(.77,(324,600,552,410)), 'hush':(.72,(325,428,349,240)),
 'yip':(.21,(311,537,409,256)), 'woof':(.32,(215,375,312,140)),
 'arf':(.255,(252,462,298,190)), 'whine':(.67,(238,417,493,376)),
 'howl':(.76,(315,605,491,237)), 'soft':(.43,(199,326,288,183)),
 'yay':(.34,(278,438,546,314)),
}
VOICES=[
 [(1.0,'k','tease'),(3.46,'b','arf'),(3.84,'b','woof'),(6.27,'k','oops'),(11.54,'k','chirp'),(12.18,'b','yip')],
 [(.34,'b','woof'),(2.8,'k','tease'),(5.3,'k','chirp'),(7.82,'b','whine'),(9.5,'b','arf'),(12.96,'b','howl')],
 [(.68,'b','howl'),(2.97,'k','ask'),(5.3,'b','yip'),(7.63,'b','howl'),(10.31,'k','oops'),(13.11,'b','arf')],
 [(1.03,'k','purr'),(2.96,'b','yip'),(4.81,'k','ask'),(8.06,'k','oops'),(11.4,'b','woof'),(12.45,'k','chirp')],
 [(1.14,'k','call'),(2.05,'b','arf'),(4.4,'b','yay'),(5.09,'b','yip'),(7.3,'k','ask'),(10.3,'b','whine'),(13.12,'k','call')],
 [(.51,'b','arf'),(2.41,'k','tease'),(10.4,'b','yip'),(12.94,'k','ask')],
 [(.82,'k','cheer'),(1.85,'b','yay'),(4.85,'b','whine'),(6.89,'k','hush'),(9.26,'b','woof'),(10.33,'k','call')],
 [(1.68,'k','hush'),(3.77,'b','soft'),(6.84,'b','arf'),(8.62,'b','woof'),(10.5,'b','whine'),(12.73,'k','chirp')],
 [(.77,'k','tease'),(3.63,'b','arf'),(5.78,'k','call'),(8.03,'b','woof'),(11.68,'k','cheer'),(12.79,'b','yay')],
 [(2.28,'k','purr'),(4.46,'b','soft'),(8.49,'k','chirp'),(10.55,'b','arf'),(12.74,'k','cheer')],
 [(.6,'k','call'),(2.73,'b','woof'),(3.13,'b','arf'),(6.01,'k','chirp'),(9.77,'b','yay'),(11.56,'k','cheer')],
 [(1.71,'k','ask'),(3.93,'b','soft'),(6.25,'k','purr'),(9.13,'b','arf'),(11.6,'k','oops'),(13.8,'k','cheer'),(14.2,'b','yay')]
]
def mouth(n,t,tag):
    for at,actor,key in VOICES[n]:
        if actor==tag:
            u=(t-at)/LINES[key][0]
            if 0<u<1:
                return sin(pi*u**(.97 if actor=='k' else .72))**.52
    return 0
