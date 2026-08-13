from PIL import Image, ImageEnhance,ImageOps
image= "none"
height= 50
width= 50
charset="Simple"
contrast=1
invert= False
chars=""

def ascii_gui(image,height,width,charset,contrast,invert,chars):          
    while True:
        
        print(f"""
        ========== ASCII GENERATOR ==========

        Image: {image}
        Resolution: {height} x {width}
        Charset: {charset}
        Contrast: {contrast}
        Invert: {invert}

        [0] Choose Image
        [1] Change Resolution
        [2] Change Charset
        [3] Change Contrast
        [4] Toggle Invert
        [5] Generate
        [6] Save
        [7] Exit""")

        choice=int(input("\n\tSelect an option: "))
        if choice==0:
            image=input("\n\tEnter image name: ")
            img=Image.open(image)
            img=img.convert("L")
        if choice==1:
            print("\n\tEnter Resolution: ")
            height=int(input("\n\tHeight: "))
            width=int(input("\n\tWidth: "))
        elif choice==2:
            print("""
                Select Character for your ASCII Image:
    
                1. Simple:   @#*+.
                2. Standard: @#$%*+=-.
                3. Detailed: █▓▒░@#$%*+=-.
                4. custom: """)
            char=int(input("just select the number: "))

            char
            if char==1:         
                chars="@#*+. "
                charset="Simple"
            elif char==2:           
                chars="@#$%*+=-. "
                charset="Standard"
            elif char==3:
                chars="█▓▒░@#$%*+=-. "
                charset="Detailed"
            elif char==4:
                chars=input("\n\tEnter your custom characters: ")
                charset="Custom"
            else:
                pass
        elif choice==3:
            
            contrast=float(input("\n\tEnter Contrast(1=default): \n\tEnter 0 to return"))
            if contrast!=0:
                enhancer=ImageEnhance.Contrast(img)
                img=enhancer.enhance(contrast)
            else:
                pass
        elif choice==4:
            print("""
    1.Invert (select this again to get back to original image)
    2. Go back""")
            i=int(input("Select an option: "))
            if i==1:
                img=ImageOps.invert(img)
                invert= not invert
            else:
                pass
        elif choice==5:
            small_img=img.resize((width,height))
            art=""
            px=small_img.load()
            for y in range(0,height):
                for x in range(0,width):
                    b=px[x,y]
                    index=b*len(chars)//256
                    
                    art+=chars[index]+" "
                    print(chars[index],end=" ")
                print()
                art+="\n"
        elif choice==6:
            name=input("Enter Name for your file: ")
            n=name+".txt"
        
            with open(n,"w",encoding="utf-8") as file:
                file.write(art)

        elif choice==7:
            break
            
ascii_gui(image,height,width,charset,contrast,invert,chars)




