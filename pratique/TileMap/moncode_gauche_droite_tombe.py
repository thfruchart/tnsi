import pyxel

#  TESTER le code de ce fichier
#  lorsque le personnage sort de l'écran... il faut qu'il reste visible
#  =>  mettre à jour l'attribut x_shift de la classe App

# lorsque le personnage n'est plus sur un "support"... il doit tomber
# COMPLETER la méthode tombe(self) dans la classe Perso qui
# - teste les coordonnées des tuiles situées SOUS le personnage
# - renvoie True si ces tuiles sont "vides"  et False sinon

tuiles_traversables = [(0,0) , (4,4), (5,4), (6,4), (7,4) ]

class Perso :
    def __init__(self):
        self.x = 88
        self.y = 88
        self.num_image = 0
        self.direction = +1 # +1 vers la droite, et -1 vers la gauche
        
    def dessine(self):
        #pyxel.blt(  x,   y  , img, u              ,  v ,  w ,               h ,transp)
        pyxel.blt(self.x,self.y,0,  8*(self.x % 4) , 56,  self.direction* 8 ,8 , 5)
    
    def tombe(self):
        """renvoie True si les cases inférieures sont vides """
        y_bas = self.y+8
        x_gauche = self.x+1
        x_droit = self.x+6
        coord1 = pyxel.tilemaps[0].pget( x_gauche//8  , y_bas//8 )
        coord2 = pyxel.tilemaps[0].pget( x_droit//8  , y_bas//8 )
        return coord1 in tuiles_traversables and coord2 in tuiles_traversables

    def gauche(self):
        """renvoie True si les cases de gauche sont libres """
        x_gauche = self.x+1
        y_haut = self.y+1
        y_bas = self.y+7
        coord1 = pyxel.tilemaps[0].pget( x_gauche//8  , y_bas//8 )
        coord2 = pyxel.tilemaps[0].pget( x_gauche//8  , y_haut//8 )
        return coord1 in tuiles_traversables and coord2 in tuiles_traversables

    def droite(self):
        """renvoie True si les cases de droite sont libres """
        x_droite = self.x+6
        y_haut = self.y+1
        y_bas = self.y+7
        coord1 = pyxel.tilemaps[0].pget( x_droite//8  , y_bas//8 )
        coord2 = pyxel.tilemaps[0].pget( x_droite//8  , y_haut//8 )
        return coord1 in tuiles_traversables and coord2 in tuiles_traversables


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
            if self.perso.droite() :
                self.perso.x += 1
                self.perso.direction = +1
        if pyxel.btn(pyxel.KEY_LEFT):
            if self.perso.gauche(): 
                self.perso.x -= 1
                self.perso.direction = -1
        # si le perso "sort" de l'écran
        decalage = self.perso.x // 128 
        self.x_shift = 128 * decalage
        
        # TEST de la méthode tombe avec un appui sur <T>
        if pyxel.btn(pyxel.KEY_T):
            print( self.perso.tombe() )
        # TEST de la méthode gauche avec un appui sur <G>
        if pyxel.btn(pyxel.KEY_G):
            print( self.perso.gauche() )
        
        if self.perso.tombe() :
            self.perso.y += 1

    def draw(self):
        pyxel.cls(0)
        # décor
        pyxel.camera(self.x_shift, 0)
        pyxel.bltm(self.x_shift, 0,  0, self.x_shift, 0, 128, 128)
        #     bltm(x,            y, tm,  u          , v, w,    h, colkey=None, rotate=0, scale=1)
        
        # perso
        self.perso.dessine()
        

App()