import socket
import os
import sys
import subprocess
from PyQt5.QtGui import QKeySequence
from PyQt5.QtCore import QLine, Qt
from PyQt5.QtWidgets import QApplication, QDialog, QDoubleSpinBox, QHBoxLayout, QLabel, QLineEdit, QMessageBox, QPushButton, QShortcut, QSpinBox, QVBoxLayout, QWidget
import json
def wav_formato(input_file,output_file):
    # Comando FFmpeg
    command = ["ffmpeg", "-i", input_file, output_file]
    # Ejecutar el comando
    subprocess.run(command, check=True)
    print("Conversión completada:", output_file)
def cerrPort(messa):
    HOST = '127.0.0.1'
    PORT = 7002 
    ADDR = (HOST, PORT)
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(ADDR)
    client.send(str.encode(messa)) 

class hotkey_info(QDialog):
    def __init__(self):  
        super().__init__() 
        self.setWindowTitle("hotkey_info") 
        self.resize(200,100) 
        self.setStyleSheet("""
        QWidget {
            background-color: #2b2b2b;
            color: #f0f0f0;
            font-family: Consolas, monospace;
            font-size: 14px;
        }
        QTableWidget {
            gridline-color: #444;
            background-color: #3c3c3c;
            alternate-background-color: #2b2b2b;
            selection-background-color: #007acc;
            selection-color: #ffffff;
        }
        QHeaderView::section {
            background-color: #444;
            color: #f0f0f0;
            padding: 4px;
            border: 1px solid #555;
        }
        QPushButton {
            background-color: #007acc;
            color: #ffffff;
            border-radius: 4px;
            padding: 6px;
        }
        QPushButton:hover {
            background-color: #005f99;
        }
        """)
        self.set_atajo("Space", self.close) 
        sd = ["F1        info key" , 
              "Space     lipsync",
              "mod 1 W    del corner",             
              "mod 2 W    betewn",             
              "mod 3 W    del jaw",             
              "mod 4 W    mov corner",             
              "mod 4 T     neutro corner",             
        ] 
        tx = "\n".join(sd)
        
        label_info = QLabel(tx) 
        layout_main = QVBoxLayout() 
        layout_main.addWidget(label_info) 
        self.setLayout(layout_main) 
        
    def set_atajo(self,key , evento): 
        self.shot_cut = QShortcut(QKeySequence(key),self)  
        self.shot_cut.activated.connect(evento) 
 
class key_audio_formato(QDialog):
    def __init__(self):  
        super().__init__() 
        self.setWindowTitle("import audio") 
        self.resize(300,100) 
        self.set_atajo("Space", self.close) 
        self.setStyleSheet("""
        QWidget {
            background-color: #2b2b2b;
            color: #f0f0f0;
            font-family: Consolas, monospace;
            font-size: 14px;
        }
        QTableWidget {
            gridline-color: #444;
            background-color: #3c3c3c;
            alternate-background-color: #2b2b2b;
            selection-background-color: #007acc;
            selection-color: #ffffff;
        }
        QHeaderView::section {
            background-color: #444;
            color: #f0f0f0;
            padding: 4px;
            border: 1px solid #555;
        }
        QPushButton {
            background-color: #007acc;
            color: #ffffff;
            border-radius: 4px;
            padding: 6px;
        }
        QPushButton:hover {
            background-color: #005f99;
        }
        """)
        
        label_info = QPushButton("path:") 
        label_info.clicked.connect(self.cover_audio)
        self.path = QLineEdit()
        layox_hori = QHBoxLayout()
        ext = QLabel(".m4a") 
        self.path.setText("/home/espiderman/Videos/aa")
        layout_main = QVBoxLayout() 
        layout_main.addLayout(layox_hori)
        layout_main.addWidget(label_info) 
        layox_hori.addWidget(self.path) 
        layox_hori.addWidget(ext) 
        self.setLayout(layout_main) 
        
    def set_atajo(self,key , evento): 
        self.shot_cut = QShortcut(QKeySequence(key),self)  
        self.shot_cut.activated.connect(evento) 
               
    def cover_audio(self):       
        wav_formato(self.path.text()+".m4a",self.path.text()+".wav")  
        
        ruta = "/home/espiderman/Documents/cppApps/exporDataAudio/data.json"
        with open(ruta, "r", encoding="utf-8") as f:
            datos = json.load(f)
        datos["path"] = self.path.text()+".wav"
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=4, ensure_ascii=False)
        
        resultado = subprocess.run(
            ["/home/espiderman/Documents/cppApps/exporDataAudio/programa"],
            capture_output=True,
            text=True
        )
        mensaje = (
            f"Código de salida: {resultado.returncode}\n\n"
            f"Salida estándar:\n{resultado.stdout}\n\n"
            f"Errores:\n{resultado.stderr}"
        )
        QMessageBox.information(
            self,
            "Info",
            mensaje,
            QMessageBox.StandardButton.Ok
        )
class VentanaBlender(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("title")
        self.resize(200, 100)
        self.boton = QPushButton("1") 
        self.boton.clicked.connect(self.setMensaje) 
        self.setWindowFlags(self.windowFlags() | Qt.WindowStaysOnTopHint)
        self.setStyleSheet("""
        QWidget {
            background-color: #2b2b2b;
            color: #f0f0f0;
            font-family: Consolas, monospace;
            font-size: 14px;
        }
        QTableWidget {
            gridline-color: #444;
            background-color: #3c3c3c;
            alternate-background-color: #2b2b2b;
            selection-background-color: #007acc;
            selection-color: #ffffff;
        }
        QHeaderView::section {
            background-color: #444;
            color: #f0f0f0;
            padding: 4px;
            border: 1px solid #555;
        }
        QPushButton {
            background-color: #007acc;
            color: #ffffff;
            border-radius: 4px;
            padding: 6px;
        }
        QPushButton:hover {
            background-color: #005f99;
        }
        """)
        self.layout_main =  QVBoxLayout() 
        self.main_horizon = QHBoxLayout() 
        self.horizo_layout = QHBoxLayout() 
        self.main_horizon.addWidget(self.boton) 
        label_offset =QLabel("offset") 
        label_scale = QLabel("scale") 
                
        self.offset_value = QSpinBox()        
        self.scale_value = QDoubleSpinBox() 
        self.scale_value.setDecimals(2)
        self.offset_value.setMaximum(2000) 
        self.offset_value.setMinimum(0) 
        self.offset_value.setValue(0) 
        self.scale_value.setMinimum(0) 
        self.scale_value.setMaximum(3) 
        self.scale_value.setValue(0.25) 
        self.layout_main.addLayout(self.main_horizon) 
        self.horizo_layout.addWidget(label_offset) 
        self.horizo_layout.addWidget(self.offset_value) 
        self.horizo_layout.addWidget(label_scale) 
        self.horizo_layout.addWidget(self.scale_value) 
        self.layout_main.addLayout(self.horizo_layout) 
        self.modex = 1    
        self.setLayout(self.layout_main) 
        self.set_atajo("Space", self.prev_mov) 
        self.set_atajo("R", self.set_lip_map) 
        self.set_atajo("2",self.close_ui) 
        self.set_atajo("F1", self.hotkey_ui) 
        self.set_atajo("F", self.formato_audio) 
        self.set_atajo("Backspace", self.set_mode) 
        self.set_atajo("Tab", self.set_modex) 
        self.set_atajo(";",self.next_mov) 
        self.set_atajo("O",self.start_key) 
        self.set_atajo("U",self.end_key) 
        self.set_atajo("W",self.remove_keys_betewen) 
        self.set_atajo("Return",self.play_anim) 
        self.set_atajo("K",self.play_blastx) 
        self.set_atajo("I",self.play_ffmpeg) 
        self.set_atajo("T",self.neutro_value) 
        self.set_atajo("P",self.switch) 
        self.set_atajo("A",self.offset_frame) 
        self.set_atajo("S",self.show_jaw) 
        self.set_atajo("D",self.show_corner) 
        self.set_atajo("N",self.switch_rig) 
    def switch_rig(self):
        try:
            self.itemsMul = ["switch","snow"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.setWindowTitle("rig : snow")
        except:
                print("no se pudo enviar el mensaje") 
                
    def show_corner(self): 
        try:
            self.itemsMul = ["show_corner"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.setWindowTitle("select corner")
        except:
                print("no se pudo enviar el mensaje") 
    def show_jaw(self): 
        try:
            self.itemsMul = ["show_jaw"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.setWindowTitle("select jaw")
        except:
                print("no se pudo enviar el mensaje") 
    def offset_frame(self): 
        try:
            self.itemsMul = ["offset_frame"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.setWindowTitle("mov <- 40")
        except:
                print("no se pudo enviar el mensaje") 
        
    def neutro_value(self): 
        try:
            if self.modex == 4:       
                self.itemsMul = ["neutro_value","corner"]      
                self.setWindowTitle("neutro corner")
            elif self.modex == 3:       
                self.itemsMul = ["neutro_value","jaw"]      
                self.setWindowTitle("neutro jaw")
            elif self.modex == 5:       
                force = str(self.scale_value.value()) 
                self.itemsMul = ["neutro_value" , "range_corner" , force]      
                self.setWindowTitle("jaw to corner")
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
        except:
                print("no se pudo enviar el mensaje") 
         
    def play_ffmpeg(self): 
        ruta = "/home/espiderman/Documents/blender/scripts/data_anim.json"
        with open(ruta, "r", encoding="utf-8") as f:
            datos = json.load(f)
        xruta= datos["current_video"]
        subprocess.run([
            "ffplay",
            "-loop", "0",
            "-autoexit",
            xruta 
        ])
        self.setWindowTitle("play video")
    def play_blastx(self): 
        try:
            if self.modex == 5:
                self.itemsMul = ["play_blastx", "current"]      
                self.setWindowTitle("play blast current")
                
            else :     
                self.itemsMul = ["play_blastx", "full"]      
                self.setWindowTitle("play blast full")
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
        except:
                print("no se pudo enviar el mensaje") 
    def play_anim(self): 
        try:
            self.itemsMul = ["play_anim"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.setWindowTitle("play blender")
        except:
                print("no se pudo enviar el mensaje") 
         
    def end_key(self): 
        try:
            self.itemsMul = ["end_key"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.setWindowTitle("END del twen")
        except:
                print("no se pudo enviar el mensaje") 
         
    def remove_keys_betewen(self): 
        try:
            if self.modex == 3: 
                self.itemsMul = ["remove_betwen_key" , "single"]      
                self.setWindowTitle("del single jaw")
            elif self.modex == 4 : 
                self.itemsMul = ["remove_betwen_key" , "corner"]      
                self.setWindowTitle("key corner")
            elif self.modex == 2 : 
                self.itemsMul = ["remove_betwen_key", "betewn"]      
                self.setWindowTitle("del range jaw")
            elif self.modex == 1 : 
                self.itemsMul = ["remove_betwen_key", "del_corner"]      
                self.setWindowTitle("del single corner")
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
        except:
                print("no se pudo enviar el mensaje") 
        
    def start_key(self): 
        try:
            self.itemsMul = ["start_key"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.setWindowTitle("START del twen")
        except:
                print("no se pudo enviar el mensaje") 
         
            
    def set_modex(self): 
        if self.modex ==3: 
            self.modex = 4 
        else : 
            self.modex = 3 
        self.boton.setText(str(self.modex)) 
         
        
    def set_mode(self): 
        if self.modex == 1:
            self.modex = 2 
        else : 
            self.modex = 1 
        self.boton.setText(str(self.modex)) 
    def hotkey_ui(self): 
        uix = hotkey_info() 
        uix.exec()
       
    def formato_audio(self): 
        uix = key_audio_formato() 
        uix.exec()
       
    def set_atajo(self,key , evento): 
        self.shot_cut = QShortcut(QKeySequence(key),self)  
        self.shot_cut.activated.connect(evento) 
                
    def close_ui(self):                
        try:
            cerrPort("cerrar")  
            print("cerrando server") 
        except:
            print("no se pudo enviar el mensaje cerrar") 
        self.close()
    def next_mov(self):
        try:
            if self.modex == 1 : 
                self.itemsMul = ["next_valle"]      
            elif self.modex == 2 :    
                self.itemsMul = ["next_cima"]      
            elif self.modex== 3:
                self.itemsMul = ["next_key"]      
            elif self.modex== 5:
                force = str(self.scale_value.value()) 
                self.itemsMul = ["next_corner","jaw", force]      
                
            elif self.modex==4:
                force = str(self.scale_value.value()) 
                self.itemsMul = ["next_corner","corner",force]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            print("mensaje enviado") 
        except:
            print("no se pudo enviar el mensaje") 
            
    def switch(self): 
        if self.modex == 4 or self.modex == 3: 
            self.modex = 5 
            self.boton.setText(str(self.modex))
    def prev_mov(self): 
        try:
            if self.modex == 1 : 
                self.itemsMul = ["prev_valle"]      
            elif self.modex == 2 :    
                self.itemsMul = ["prev_cima"]      
            elif self.modex== 3:
                self.itemsMul = ["prev_key"]      
            elif self.modex== 5:
                force = str(self.scale_value.value()) 
                self.itemsMul = ["prev_corner", "jaw", force]      
            elif self.modex== 4:
                force = str(self.scale_value.value()) 
                self.itemsMul = ["prev_corner", "corner", force]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            print("mensaje enviado") 
        except:
            print("no se pudo enviar el mensaje") 
    def set_lip_map(self): 
        try:
            if self.modex == 1: 
                offsex = str(self.offset_value.value()) 
                scalex = str(self.scale_value.value())
                self.itemsMul = ["lipsync",offsex , scalex]      
                self.setWindowTitle("lipsync")
                ruta = "/home/espiderman/Documents/blender/scripts/data_anim.json"
                with open(ruta, "r", encoding="utf-8") as f:
                    datos = json.load(f)
                datos["offset"] = offsex
                datos["scale"] = scalex
                with open(ruta, "w", encoding="utf-8") as f:
                    json.dump(datos, f, indent=4, ensure_ascii=False)
                
                
            elif self.modex== 2:
            
                ruta = "/home/espiderman/Documents/blender/scripts/data_anim.json"
                with open(ruta, "r", encoding="utf-8") as f:
                    datos = json.load(f)
                offsex= datos["offset"]
                scalex= datos["scale"]
                self.itemsMul = ["lip_reload",offsex , scalex]      
                self.setWindowTitle("lip reload")
            elif self.modex == 5: 
                ruta = "/home/espiderman/Documents/blender/scripts/data_anim.json"
                with open(ruta, "r", encoding="utf-8") as f:
                    datos = json.load(f)
                offsex= datos["offset"]
                scalex= datos["scale"]
                self.itemsMul = ["lip_range",offsex , scalex]      
                self.setWindowTitle("lip range")
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
        except:
                print("no se pudo enviar el mensaje") 
    def setMensaje(self): 
        print("manuel")  
        

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    window = VentanaBlender()
    window.show()
    sys.exit(app.exec_())
