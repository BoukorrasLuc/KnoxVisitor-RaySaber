"""Désassembleur complet d'une méthode d'une classe Java du jeu (noms d'opcodes, constantes).
Usage : python3 -I -B dev/disasm.py <Classe.class> <méthode> [offset max]
Extraire une classe : unzip -o "$PZ/projectzomboid.jar" fmod/fmod/FMODSoundEmitter.class -d /tmp/jar"""
import struct, sys
OPS = "nop aconst_null iconst_m1 iconst_0 iconst_1 iconst_2 iconst_3 iconst_4 iconst_5 lconst_0 lconst_1 fconst_0 fconst_1 fconst_2 dconst_0 dconst_1 bipush sipush ldc ldc_w ldc2_w iload lload fload dload aload iload_0 iload_1 iload_2 iload_3 lload_0 lload_1 lload_2 lload_3 fload_0 fload_1 fload_2 fload_3 dload_0 dload_1 dload_2 dload_3 aload_0 aload_1 aload_2 aload_3 iaload laload faload daload aaload baload caload saload istore lstore fstore dstore astore istore_0 istore_1 istore_2 istore_3 lstore_0 lstore_1 lstore_2 lstore_3 fstore_0 fstore_1 fstore_2 fstore_3 dstore_0 dstore_1 dstore_2 dstore_3 astore_0 astore_1 astore_2 astore_3 iastore lastore fastore dastore aastore bastore castore sastore pop pop2 dup dup_x1 dup_x2 dup2 dup2_x1 dup2_x2 swap iadd ladd fadd dadd isub lsub fsub dsub imul lmul fmul dmul idiv ldiv fdiv ddiv irem lrem frem drem ineg lneg fneg dneg ishl lshl ishr lshr iushr lushr iand land ior lor ixor lxor iinc i2l i2f i2d l2i l2f l2d f2i f2l f2d d2i d2l d2f i2b i2c i2s lcmp fcmpl fcmpg dcmpl dcmpg ifeq ifne iflt ifge ifgt ifle if_icmpeq if_icmpne if_icmplt if_icmpge if_icmpgt if_icmple if_acmpeq if_acmpne goto jsr ret tableswitch lookupswitch ireturn lreturn freturn dreturn areturn return getstatic putstatic getfield putfield invokevirtual invokespecial invokestatic invokeinterface invokedynamic new newarray anewarray arraylength athrow checkcast instanceof monitorenter monitorexit wide multianewarray ifnull ifnonnull goto_w jsr_w".split()
def parse(path):
    d = open(path, "rb").read(); p = 8
    n = struct.unpack(">H", d[p:p+2])[0]; p += 2
    cp = [None]*n; i = 1
    while i < n:
        t = d[p]
        if t == 1:
            l = struct.unpack(">H", d[p+1:p+3])[0]; cp[i] = ("utf8", d[p+3:p+3+l].decode("utf8","replace")); p += 3+l
        elif t == 3: cp[i] = ("int", struct.unpack(">i", d[p+1:p+5])[0]); p += 5
        elif t == 4: cp[i] = ("float", struct.unpack(">f", d[p+1:p+5])[0]); p += 5
        elif t == 5: cp[i] = ("long", struct.unpack(">q", d[p+1:p+9])[0]); p += 9; i += 1
        elif t == 6: cp[i] = ("double", struct.unpack(">d", d[p+1:p+9])[0]); p += 9; i += 1
        elif t in (7,8,16,19,20): cp[i] = (t, struct.unpack(">H", d[p+1:p+3])[0]); p += 3
        elif t in (9,10,11,12,17,18): cp[i] = (t, struct.unpack(">HH", d[p+1:p+5])); p += 5
        elif t == 15: cp[i] = (t, None); p += 4
        else: raise ValueError(t)
        i += 1
    def utf(k): return cp[k][1]
    def ref(k):
        t, v = cp[k]
        if t in (9,10,11):
            cls = utf(cp[v[0]][1]); nt = cp[v[1]][1]
            return f"{cls.split('/')[-1]}.{utf(nt[0])}"
        if t == 7: return utf(v)
        if t == 8: return repr(utf(v))
        if t in ("int","float","long","double"): return f"{t}:{v}"
        if t == 18: return f"indy#{utf(cp[v[1]][1][0])}"
        return str(cp[k])
    p += 6
    ni = struct.unpack(">H", d[p:p+2])[0]; p += 2+2*ni
    for section in range(2):
        cnt = struct.unpack(">H", d[p:p+2])[0]; p += 2; items = []
        for _ in range(cnt):
            acc, nm, ds, ac = struct.unpack(">HHHH", d[p:p+8]); p += 8; attrs = {}
            for _ in range(ac):
                an, al = struct.unpack(">HI", d[p:p+6]); attrs[utf(an)] = d[p+6:p+6+al]; p += 6+al
            items.append((utf(nm), utf(ds), attrs))
        if section == 1: return items, ref
def disasm(code_attr, ref, maxoff):
    code_len = struct.unpack(">I", code_attr[4:8])[0]; c = code_attr[8:8+code_len]; i = 0
    while i < len(c) and i <= maxoff:
        op = c[i]; name = OPS[op] if op < len(OPS) else f"op{op:#x}"; arg = ""; ln = 1
        if op == 0x10: arg = str(struct.unpack('>b', c[i+1:i+2])[0]); ln = 2
        elif op == 0x11: arg = str(struct.unpack('>h', c[i+1:i+3])[0]); ln = 3
        elif op == 0x12: arg = ref(c[i+1]); ln = 2
        elif op in (0x13,0x14): arg = ref(struct.unpack('>H', c[i+1:i+3])[0]); ln = 3
        elif op in (0x15,0x16,0x17,0x18,0x19,0x36,0x37,0x38,0x39,0x3a,0xa9,0xbc): arg = str(c[i+1]); ln = 2
        elif op == 0x84: arg = f"{c[i+1]} {struct.unpack('>b', c[i+2:i+3])[0]}"; ln = 3
        elif 0x99 <= op <= 0xa8 or op in (0xc6,0xc7): arg = f"->{i+struct.unpack('>h', c[i+1:i+3])[0]}"; ln = 3
        elif op in (0xc8,0xc9): ln = 5
        elif op in (0xb2,0xb3,0xb4,0xb5,0xb6,0xb7,0xb8,0xbb,0xbd,0xc0,0xc1): arg = ref(struct.unpack('>H', c[i+1:i+3])[0]); ln = 3
        elif op in (0xb9,0xba): arg = ref(struct.unpack('>H', c[i+1:i+3])[0]); ln = 5
        elif op == 0xc5: ln = 4
        elif op == 0xc4: ln = 6 if c[i+1] == 0x84 else 4
        elif op == 0xaa:
            j = (i+4) & ~3; lo, hi = struct.unpack(">ii", c[j+4:j+12]); ln = j+12+4*(hi-lo+1)-i
        elif op == 0xab:
            j = (i+4) & ~3; np_ = struct.unpack(">i", c[j+4:j+8])[0]; ln = j+8+8*np_-i
        print(f"   {i}: {name} {arg}"); i += ln
if __name__ == "__main__":
    methods, ref = parse(sys.argv[1]); maxoff = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
    for name, desc, attrs in methods:
        if name == sys.argv[2]:
            print("==", name, desc); disasm(attrs["Code"], ref, maxoff)
