import sys
from PIL import Image
S='/tmp/claude-0/s/191856514490/scratchpad/';K=sys.argv[1].split(',');c=int(sys.argv[2]) if len(sys.argv)>2 else 2;w=1600//c;h=w*9//16
a=Image.new('RGB',(1600,h*((len(K)+c-1)//c)))
for i,k in enumerate(K):a.paste(Image.open(S+f'f_{k}.png').resize((w,h),Image.BOX),((i%c)*w,i//c*h))
a.save(S+'platos.png')
