package com.example.hophop

import android.graphics.BitmapFactory
import android.os.Bundle
import android.widget.Button
import androidx.appcompat.app.AppCompatActivity
import android.util.Base64
import com.chaquo.python.Python
import com.chaquo.python.android.AndroidPlatform

class MetricasActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.metricas)

        val btnVolver = findViewById<Button>(R.id.btnVolverMetricas)

        btnVolver.setOnClickListener {
            finish()
        }

        if (!Python.isStarted()) {
            Python.start(AndroidPlatform(this))
        }
        val py = Python.getInstance()
        val moduloPython = py.getModule("analytics_engine")

// 1. Obtener los datos JSON (Aquí usamos tu GameDataManager)
        val gameDataManager = GameDataManager(this)
// Nota: Necesitamos que gameDataManager tenga una función que devuelva el JSON String de TODAS las partidas
// Si no la tienes, usa el método obtenerPartidasComoJSONArray() que vi en tu código
        val jsonPartidas = gameDataManager.obtenerPartidasComoJSONArray()

// Si no hay datos, evita errores
        if (jsonPartidas == "[]" || jsonPartidas.isEmpty()) {
            // Manejar caso vacío (mostrar aviso)
        } else {
            // 2. Generar Gráfica Puntuaciones
            val base64Puntos = moduloPython.callAttr("generar_grafica_puntuaciones", jsonPartidas).toString()
            val imageBytes1 = Base64.decode(base64Puntos, Base64.DEFAULT)
            val bitmap1 = BitmapFactory.decodeByteArray(imageBytes1, 0, imageBytes1.size)
            // Asignar al ImageView correcto (busca el ID en tu XML, ej: imageViewPuntuaciones)
            // findViewById<ImageView>(R.id.tu_id_imagen_puntuacion).setImageBitmap(bitmap1)

            // 3. Generar Gráfica Animales
            val base64Animales = moduloPython.callAttr("generar_grafica_animales", jsonPartidas).toString()
            val imageBytes2 = Base64.decode(base64Animales, Base64.DEFAULT)
            val bitmap2 = BitmapFactory.decodeByteArray(imageBytes2, 0, imageBytes2.size)
            // Asignar al ImageView correcto

            // 4. Generar Gráfica Importancia ML
            val base64ML = moduloPython.callAttr("generar_grafica_importancia", jsonPartidas).toString()
            val imageBytes3 = Base64.decode(base64ML, Base64.DEFAULT)
            val bitmap3 = BitmapFactory.decodeByteArray(imageBytes3, 0, imageBytes3.size)
            // Asignar al ImageView correcto

            // 5. Obtener Precisión
            val precision = moduloPython.callAttr("obtener_precision_modelo", jsonPartidas).toString()
            // findViewById<TextView>(R.id.txtPrecision).text = precision
        }
    }
}