import cv2
import mediapipe as mp
import pygame
import numpy as np

class GestureDetector:
    def __init__(self):
        # Inicializa câmera e MediaPipe
        self.cap = cv2.VideoCapture(0)
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.5
        )
        self.mp_draw = mp.solutions.drawing_utils
        
        # Controle de tempo para gestos
        self.last_gesture_time = 0
        self.gesture_cooldown = 2.0  # 2 segundos de cooldown
        
        # Frame da câmera processado para Pygame
        self.frame_surface = None
        self.frame_size = (320, 240)

    def processar_frame(self):
        """Captura e processa um frame da câmera"""
        ret, frame = self.cap.read()
        if not ret:
            return None, None
            
        # Espelha horizontalmente o frame
        frame = cv2.flip(frame, 1)
        frame = cv2.resize(frame, self.frame_size)
        
        # Processa o frame para detecção de mãos
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(frame_rgb)
        
        # Desenha os landmarks das mãos se detectadas
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                self.mp_draw.draw_landmarks(frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
        
        # Converte o frame para formato Pygame sem rotação adicional
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        self.frame_surface = pygame.surfarray.make_surface(frame_rgb.swapaxes(0,1))
        
        return frame, results.multi_hand_landmarks if results.multi_hand_landmarks else None

    def detectar_dedos(self, landmarks):
        """Detecta número de dedos levantados"""
        if not landmarks:
            return 0
            
        # Pontas dos dedos (exceto polegar)
        finger_tips = [8, 12, 16, 20]  # índice, médio, anelar, mindinho
        finger_bases = [6, 10, 14, 18]  # bases dos dedos
        
        dedos_levantados = 0
        
        # Verifica cada dedo (exceto polegar)
        for tip, base in zip(finger_tips, finger_bases):
            if landmarks[0].landmark[tip].y < landmarks[0].landmark[base].y:
                dedos_levantados += 1
                
        return dedos_levantados

    def detectar_joinha(self, landmarks):
        """Detecta gesto de joinha (polegar para cima)"""
        if not landmarks:
            return False
            
        thumb_tip = landmarks[0].landmark[4]  # Ponta do polegar
        thumb_base = landmarks[0].landmark[2]  # Base do polegar
        
        return thumb_tip.y < thumb_base.y

    def detectar_dislike(self, landmarks):
        """Detecta gesto de dislike (polegar para baixo)"""
        if not landmarks:
            return False
            
        thumb_tip = landmarks[0].landmark[4]  # Ponta do polegar
        thumb_base = landmarks[0].landmark[2]  # Base do polegar
        wrist = landmarks[0].landmark[0]      # Pulso
        
        return thumb_tip.y > thumb_base.y and thumb_tip.y > wrist.y

    def pode_detectar_gesto(self):
        """Verifica se passou tempo suficiente desde o último gesto"""
        tempo_atual = pygame.time.get_ticks()
        if (tempo_atual - self.last_gesture_time) / 1000 > self.gesture_cooldown:
            self.last_gesture_time = tempo_atual
            return True
        return False

    def get_frame_surface(self):
        """Retorna a superfície Pygame do último frame processado"""
        return self.frame_surface

    def __del__(self):
        """Libera recursos ao destruir o objeto"""
        if self.cap.isOpened():
            self.cap.release()
        self.hands.close()