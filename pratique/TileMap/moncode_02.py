import pyxel

# 1 # TESTER le code de ce fichier
# a) quelles sont les coordonnées du rectangle blanc défini ligne
# b) pourquoi n'est-il pas affiché en entier ?
# 2 #  regarder la documentation des commandes
#  pyxel.camera
#  pyxel.bltm
#  tester le fonctionnement des touches " + "   et " - " du pavé numérique



class App:
    def __init__(self):
        pyxel.init(128,128, title="Lab")
        pyxel.load('lab.pyxres')
        self.x_shift = 0
        # démarrage du jeu
        pyxel.mouse(True)
        pyxel.run(self.update,self.draw)
        
    
    def update(self):
        # coordonnées de la souris dans l'écran
        if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
            print(pyxel.mouse_x, pyxel.mouse_y)
        # coordonnées de la tuile dessinée à l'endroit du clic
        if pyxel.btnp(pyxel.MOUSE_BUTTON_RIGHT):
            x1 = pyxel.mouse_x + self.x_shift
            print(pyxel.tilemaps[0].pget( x1//8  , pyxel.mouse_y //8 ) )
        # décalage horizontal
        if pyxel.btn(pyxel.KEY_KP_PLUS):
            self.x_shift += 1
        if pyxel.btn(pyxel.KEY_KP_MINUS):
            self.x_shift -= 1

    def draw(self):
        pyxel.cls(0)
        
        # décor
        pyxel.camera(self.x_shift, 0)
        pyxel.bltm(self.x_shift, 0,  0, self.x_shift, 0, 128, 128)
        #     bltm(x,            y, tm,  u          , v, w,    h, colkey=None, rotate=0, scale=1)        
        
        # RECTANGLE BLANC
        pyxel.rect(120, 64, 100,12,7)

App()