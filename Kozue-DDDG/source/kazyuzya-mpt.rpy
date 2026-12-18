layeredimage kazyuzya base:
    at [renpy.partial(Flatten, drawable_resolution=False)]


    always "mod_assets/MPT/kazyuzya/bases/head.png"


    group outfit:
        attribute uniform null
        attribute casual null
        attribute casual2 null


    group left:
        anchor (0,0)
        subpixel True
        attribute lhip default if_any(["uniform"]):
            "mod_assets/MPT/kazyuzya/bases/base00.png"
        attribute lhip default if_any(["casual"]):
            "mod_assets/MPT/kazyuzya/bases/Sbase00.png"
        attribute lhip default if_any(["casual2"]):
            "mod_assets/MPT/kazyuzya/bases/Tbase00.png"
        attribute lup if_any(["uniform"]):
            "mod_assets/MPT/kazyuzya/bases/base10.png"
        attribute lup if_any(["casual"]):
            "mod_assets/MPT/kazyuzya/bases/Sbase10.png"
        attribute lup if_any(["casual2"]):
            "mod_assets/MPT/kazyuzya/bases/Tbase10.png"
        attribute ldown if_any(["uniform"]):
            "mod_assets/MPT/kazyuzya/bases/base20.png"
        attribute ldown if_any(["casual"]):
            "mod_assets/MPT/kazyuzya/bases/Sbase20.png"
        attribute ldown if_any(["casual2"]):
            "mod_assets/MPT/kazyuzya/bases/Tbase20.png"

    group right:
        anchor (0,0)
        subpixel True
        attribute rhip default if_any(["uniform"]):
            "mod_assets/MPT/kazyuzya/bases/base01.png"
        attribute rhip default if_any(["casual"]):
            "mod_assets/MPT/kazyuzya/bases/Sbase01.png"
        attribute rhip default if_any(["casual2"]):
            "mod_assets/MPT/kazyuzya/bases/Tbase01.png"
        attribute rup if_any(["uniform"]):
            "mod_assets/MPT/kazyuzya/bases/base11.png"
        attribute rup if_any(["casual"]):
            "mod_assets/MPT/kazyuzya/bases/Sbase11.png"
        attribute rup if_any(["casual2"]):
            "mod_assets/MPT/kazyuzya/bases/Tbase11.png"
        attribute rdown if_any(["uniform"]):
            "mod_assets/MPT/kazyuzya/bases/base21.png"
        attribute rdown if_any(["casual"]):
            "mod_assets/MPT/kazyuzya/bases/Sbase21.png"
        attribute rdown if_any(["casual2"]):
            "mod_assets/MPT/kazyuzya/bases/Tbase21.png"
    
    
    
            
    group eye:

        anchor (0,0)
        subpixel True

        xsize (960)
        ysize (960)

        attribute e0 default:
            "mod_assets/MPT/kazyuzya/eyes/e0.png"
        attribute e1:
            "mod_assets/MPT/kazyuzya/eyes/e1.png"
        attribute e2:
            "mod_assets/MPT/kazyuzya/eyes/e2.png"
        attribute e3:
            "mod_assets/MPT/kazyuzya/eyes/e3.png"
        attribute e4:
            "mod_assets/MPT/kazyuzya/eyes/e4.png"
        attribute e5:
            "mod_assets/MPT/kazyuzya/eyes/e5.png"


    group brow:

        anchor (0,0)
        subpixel True

        xsize (960)
        ysize (960)

        attribute b0 default:
            "mod_assets/MPT/kazyuzya/brows/b0.png"
        attribute b1:
            "mod_assets/MPT/kazyuzya/brows/b1.png"
        attribute b2:
            "mod_assets/MPT/kazyuzya/brows/b2.png"
        attribute b3:
            "mod_assets/MPT/kazyuzya/brows/b3.png"
        attribute b4:
            "mod_assets/MPT/kazyuzya/brows/b4.png"


    group nose:

        anchor (0,0)
        subpixel True

        xsize (960)
        ysize (960)

        attribute n1 default:
            "mod_assets/MPT/kazyuzya/nose/bl.png"
        attribute n2:
            "mod_assets/MPT/kazyuzya/nose/bm.png"
        attribute n2:
            "mod_assets/MPT/kazyuzya/nose/bh.png"


    group sweat:

        attribute s0 default null
        attribute s1:
            "mod_assets/MPT/kazyuzya/nose/ds.png"

            


    group mouth:

        anchor (0,0)
        subpixel True

        xsize (960)
        ysize (960)

        attribute m0 default:
            "mod_assets/MPT/kazyuzya/mouth/m0.png"
        attribute m1:
            "mod_assets/MPT/kazyuzya/mouth/m1.png"
        attribute m2:
            "mod_assets/MPT/kazyuzya/mouth/m2.png"
        attribute m3:
            "mod_assets/MPT/kazyuzya/mouth/m3.png"
        attribute m4:
            "mod_assets/MPT/kazyuzya/mouth/m4.png"
        attribute m5:
            "mod_assets/MPT/kazyuzya/mouth/m5.png"
        attribute m6:
            "mod_assets/MPT/kazyuzya/mouth/m6.png"
        attribute m7:
            "mod_assets/MPT/kazyuzya/mouth/m7.png"