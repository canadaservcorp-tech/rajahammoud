import os,base64,json,sys
site=sys.argv[1];out=sys.argv[2]
h=open(os.path.join(site,"index.html")).read()
works=open(os.path.join(site,"works.js")).read()
imgs={}
for f in sorted(os.listdir(os.path.join(site,"img/mini"))):
    imgs[f[:-5]]="data:image/webp;base64,"+base64.b64encode(open(os.path.join(site,"img/mini",f),"rb").read()).decode()
inline="<script>\n"+works+"\nwindow.IMG="+json.dumps(imgs,separators=(",",":"))+";\n</script>"
h=h.replace('<script src="works.js"></script>',inline)
open(out,"w").write(h)
print(os.path.getsize(out)/1e6,"MB")
