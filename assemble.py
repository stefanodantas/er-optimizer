import re,sys
B="/mnt/user-data/outputs/build/"
t=open(B+"tpl2.html",encoding="utf8").read()
g=lambda f:open(B+f,encoding="utf8").read().replace("</","<\\/")
out=t.replace("/*TB*/",g("tb.json"),1).replace("/*WC*/",g("wc_full.json"),1).replace("/*WT*/",g("wt_full.json"),1).replace("/*DB*/",g("db_full.json"),1)
open("/mnt/user-data/outputs/elden_ring_armor_optimizer.html","w",encoding="utf8").write(out)
open("/home/claude/app/t.js","w",encoding="utf8").write(re.findall(r"<script>(.*?)</script>",out,re.S)[-1])
print("app built:",round(len(out)/1024),"KB")
