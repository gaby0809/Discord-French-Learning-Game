import discord
from discord.ext import commands
from keras.models import load_model
from PIL import Image, ImageOps
import numpy as np
import os

# Configuración del bot
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# Cargar modelo y etiquetas
model = load_model("keras_model.h5", compile=False)
class_names = open("labels.txt", "r").readlines()

def get_class(model_path, labels_path, image_path):
    try:
        model = load_model(model_path, compile=False)
        class_names = open(labels_path, "r").readlines()

        data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)
        image = Image.open(image_path).convert("RGB")

        size = (224, 224)
        image = ImageOps.fit(image, size, Image.Resampling.LANCZOS)

        image_array = np.asarray(image)
        normalized_image_array = (image_array.astype(np.float32) / 127.5) - 1
        data[0] = normalized_image_array

        prediction = model.predict(data)
        index = np.argmax(prediction)
        class_name = class_names[index].strip()
        confidence_score = prediction[0][index]

        return f"Clase: **{class_name}**\nConfianza: {confidence_score:.2f}"
    except Exception as e:
        return f"❌ Error en la inferencia: {str(e)}"

@bot.event
async def on_ready():
    print(f'✅ Bot conectado como {bot.user}')

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    
    if message.attachments:
        for attachment in message.attachments:
            if attachment.filename.lower().endswith((".png", ".jpg", ".jpeg")):
                try:
                    file_path = f"temp_{attachment.filename}"
                    await attachment.save(file_path)

                    result = get_class("keras_model.h5", "labels.txt", file_path)
                    await message.channel.send(result)

                    os.remove(file_path)
                except Exception as e:
                    await message.channel.send(f"❌ No se pudo procesar la imagen: {str(e)}")

    await bot.process_commands(message)

# Reemplaza con tu token real
bot.run("TU_TOKEN_DISCORD")
