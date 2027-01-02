extends RefCounted
## Comprobaciones de piezas sueltas del juego en linea.
var ok:=0;var ko:=0
func chk(n:String,c:bool)->void:
	if c:ok+=1
	else:ko+=1
	print("  ","BIEN " if c else "FALLO ",n)
func start(m)->void:
	await m.get_tree().process_frame
	# voz: comprimir y descomprimir un tono que cambia
	var e:=0.;var s:=0.;var ph:=0.
	for k in 40:
		var a:=PackedInt32Array()
		for i in Voz.N:ph+=TAU*(180.+k*22.)/Voz.R;a.append(int(sin(ph)*9000.+sin(ph*2.7)*3000.))
		var b:PackedByteArray=Voz.encode(a);var o:PackedVector2Array=Voz.decode(b)
		if k>1:for i in Voz.N:var d:=a[i]/32768.-o[i].x;e+=d*d;s+=pow(a[i]/32768.,2)
	var snr:=10.*log(s/e)/log(10.);chk("voz: calidad del codec %.1f dB"%snr,snr>18.);chk("voz: 244 bytes cada 40 ms",Voz.encode(PackedInt32Array(range(Voz.N))).size()==244)
	# cifrado del punto de encuentro
	var g:=Sig.new();g.key="hola".sha256_buffer();var c:=g.enc({t="j",p=7,c=[["10.0.0.2",5]]});var r:=g.dec(c);chk("sala: mensaje cifrado ida y vuelta",r.get("p",0)==7 and r.c[0][0]=="10.0.0.2");chk("sala: no se lee sin la clave",not c.get_string_from_ascii().contains("10.0"));g.key="otra".sha256_buffer();chk("sala: otra clave no entra",g.dec(c).is_empty());g.free()
	chk("codigo en minusculas y con guiones",Net.clean(" ab-c2 3z")=="ABC23Z")
	# dialogos: nunca habla quien no juega
	var bad:=[];var cinco:=[]
	for mask in range(1,32):
		var P:=[];for i in 5:if mask>>i&1:P.append(Data.HERO[i])
		for rot in P.size():
			var Q:=P.slice(rot)+P.slice(0,rot);var L:=Dlg.intro(Q)+Dlg.fin(Q);if Q.size()==5:L=Dlg.intro(Q)
			for n in range(1,11):L+=Dlg.scene(n,Q)+Dlg.outro(n,Q)
			for k in Data.BOSSIN:L+=Dlg.bossin(k,Q)
			for l in L:
				if Data.HERO.has(l[0]) and not Q.has(l[0]):bad.append([Q,l])
				if l[0].length()<2 or String(l[2]).contains("{"):bad.append(["papel",l]) if l[0]!="*" else null
				if Q.size()<5 and(l[2].contains("cinco contra") or l[2].contains("Cinco contra") or l[2].contains("somos cinco") or l[2].contains("nosotros cinco")):cinco.append(l[2])
				for h in[["Joaquín","rubio"],["Nacho","profe"],["Joserra","rockero"],["Fran","veterano"],["Polisia","tanque"]]:if l[2].contains(h[0]) and not Q.has(h[1]):bad.append([h[0],l[2]])
	var B:={};for x in bad:B[str(x[-1])]=1
	chk("dialogos: solo hablan los que juegan %s"%str(B.keys().slice(0,6)),bad.is_empty());chk("dialogos: nadie dice que sois cinco %s"%str(cinco.slice(0,3)),cinco.is_empty());chk("final: 29 viñetas",Dlg.fin(["rubio"]).size()==29 and Dlg.fin(["rubio","profe"]).size()==29)
	print("PIEZAS bien=%d fallos=%d"%[ok,ko]);m.get_tree().quit(1 if ko else 0)
