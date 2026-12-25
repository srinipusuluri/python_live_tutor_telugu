"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 2 – ML algorithms (11–20) | పాఠం 138: 18. K-Means గుంపులు (K-Means Clustering)

K-Means ఎలాంటి labels లేకుండానే, ఒకేలా ఉన్న points ను k గుంపులు (clusters) గా చేస్తుంది. దీన్ని unsupervised learning అంటారు.

ఉదాహరణకు, Hyderabad లోని ఒక supermarket తన customers ను వాళ్ళ shopping అలవాట్లను బట్టి గుంపులుగా విభజించడం.

Run చేయడానికి:  python A2_18_k_means_clustering.py

ఆశించిన output (Expected output):
    Group 0: [[10, 30], [11, 28], [12, 35]]
    Group 1: [[3, 200], [2, 220], [4, 210]]
    Group 2: [[2, 20], [3, 25], [2, 22]]
    New customer [3, 24] -> group 2
"""

# K-MEANS CLUSTERING: labels లేకుండా ఒకేలా ఉన్న points ను గుంపులుగా చేస్తుంది (unsupervised learning)
# clustering tool ను import చేద్దాం
from sklearn.cluster import KMeans

# [నెలకు visits, సగటు ఖర్చు dollars లో]
# వేర్వేరు shopping అలవాట్లు ఉన్న తొమ్మిది మంది customers
# ఇక్కడ labels లేవు: model తనంతట తానే గుంపులను కనుగొనాలి
customers = [[2, 20], [3, 25], [2, 22], [10, 30], [11, 28], [12, 35],
             [3, 200], [2, 220], [4, 210]]

# వీటిని మార్చి మళ్ళీ run చేయండి
number_of_groups = 3   # INPUT: గుంపుల సంఖ్య (1 నుంచి 9)
new_customer = [3, 24]   # INPUT: కొత్త customer [visits, ఖర్చు]

# ప్రతి customer కు ఒక group number వస్తుంది
model = KMeans(n_clusters=number_of_groups, random_state=42, n_init=10)
# n_init=10 అంటే 10 వేర్వేరు మొదలు స్థానాలు ప్రయత్నించి, అన్నిటికంటే మంచిదాన్ని ఉంచుకుంటుంది
groups = model.fit_predict(customers)

# ఏ group లో ఎవరు ఉన్నారో చూపిద్దాం
# Group numbers కేవలం పేర్లు మాత్రమే; వాటి క్రమానికి అర్థం లేదు
for group in range(number_of_groups):
    # ఈ group number వచ్చిన customers ను సేకరిస్తుంది
    members = [c for c, g in zip(customers, groups) if g == group]
    print(f"Group {group}: {members}")

# కొత్త customer ఏ group కి చెందుతారు?
print("New customer", new_customer, "-> group", model.predict([new_customer])[0])
