
router="SRX 3500"
if router.startswith('ASR'):
    router_type = 'ASR'
elif router.startswith('SRX'):
    router_type= 'SRX'
else:
    router_type = 'Unknown'
print(router_type)

