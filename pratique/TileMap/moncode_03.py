import pyxel

#  TESTER le code de ce fichier
#  lorsque le personnage sort de l'écran... il faut qu'il reste visible
#  =>  mettre à jour l'attribut x_shift de la classe App

# lorsque le personnage n'est plus sur un "support"... il doit tomber
# COMPLETER la méthode tombe(self) dans la classe Perso qui
# - teste les coordonnées des tuiles situées SOUS le personnage
# - renvoie True si ces tuiles sont "vides"  et False sinon


class Perso :
    def __init__(self):
        self.x = 88
        self.y = 88
        
    def dessine(self):
        #pyxel.rect(self.x,self.y,            8,8,9)
        pyxel.blt(self.x,self.y,0,  0 , 56,  8,8,5)
    
    def tombe(self):
        """renvoie True si les cases inférieures sont vides """
        y_bas = self.y+8
        x_gauche = self.x+1
        x_droit = self.x+6
        coord1 = pyxel.tilemaps[0].pget( 0  , 0 )
        coord2 = pyxel.tilemaps[0].pget( 0  , 0 )
        return "à compléter"

class App:
    def __init__(self):
        pyxel.init(128,128, title="Lab")
        pyxel.load('lab.pyxres')
        self.x_shift = 0
        # Personnage
        self.perso = Perso()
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
        
        # DEPLACEMENT DU PERSONNAGE
        if pyxel.btn(pyxel.KEY_RIGHT):
            self.perso.x += 1
        if pyxel.btn(pyxel.KEY_LEFT):
            self.perso.x -= 1
        
        # TEST de la méthode tombe avec un appui sur <T>
        if pyxel.btn(pyxel.KEY_T):
            print( self.perso.tombe() )

    def draw(self):
        pyxel.cls(0)
        # décor
        pyxel.camera(self.x_shift, 0)
        pyxel.bltm(self.x_shift, 0,  0, self.x_shift, 0, 128, 128)
        #     bltm(x,            y, tm,  u          , v, w,    h, colkey=None, rotate=0, scale=1)
        
        # perso
        self.perso.dessine()
        

App()