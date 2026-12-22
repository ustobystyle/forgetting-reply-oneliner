"""Entry for make.fun bounty."""
import os
TEXT="Sorry — I replied in my head so confidently that my phone assumed you'd heard it."
def main():
 out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output");os.makedirs(out,exist_ok=True)
 open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(TEXT+"\n")
 print(TEXT)
if __name__=="__main__":main()
