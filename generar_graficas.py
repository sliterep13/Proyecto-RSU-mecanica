import math
import matplotlib.pyplot as plt
import numpy as np
from mod_rectangular import momento_inercia_rectangular, esfuerzo_normal_rectangular
from mod_circular import (
    momento_inercia_circular,
    momento_polar_inercia_circular,
    deformacion_barra_circular,
    momento_torsion_barra_circular,
)


def grafica_momento_inercia_rectangular():
    """Gráfica del momento de inercia rectangular variando base y altura."""
    # Crea la figura con dos gráficas para comparar cómo cambia el momento de inercia.
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Gráfica 1: Variando la altura (base fija).
    # Esta parte sirve para calcular y mostrar cómo cambia el momento de inercia al modificar la altura.
    alturas = np.linspace(1, 50, 100)
    base_fija = 20
    momentos = [momento_inercia_rectangular(base_fija, h) for h in alturas]
    
    # Dibuja la primera gráfica con línea azul y el área sombreada debajo.
    ax1.plot(alturas, momentos, 'b-', linewidth=2)
    ax1.set_xlabel('Altura (mm)', fontsize=11)
    ax1.set_ylabel('Momento de Inercia (mm⁴)', fontsize=11)
    ax1.set_title(f'Momento de Inercia Rectangular\n(Base fija = {base_fija} mm)', fontsize=12, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    ax1.fill_between(alturas, momentos, alpha=0.3)
    
#esta oarte significa esit *******

    # Gráfica 2: Variando la base (altura fija).
    # Esta parte sirve para calcular y mostrar cómo cambia el momento de inercia al modificar la base.
    bases = np.linspace(1, 50, 100)
    altura_fija = 20
    momentos = [momento_inercia_rectangular(b, altura_fija) for b in bases]
    
    # Dibuja la segunda gráfica con línea roja y el área sombreada debajo.
    ax2.plot(bases, momentos, 'r-', linewidth=2)
    ax2.set_xlabel('Base (mm)', fontsize=11)
    ax2.set_ylabel('Momento de Inercia (mm⁴)', fontsize=11)
    ax2.set_title(f'Momento de Inercia Rectangular\n(Altura fija = {altura_fija} mm)', fontsize=12, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    ax2.fill_between(bases, momentos, alpha=0.3, color='red')
    
    # Ajusta los espacios para que las gráficas se vean bien organizadas.
    plt.tight_layout()
    # Guarda la imagen resultante en un archivo PNG.
    plt.savefig('01_momento_inercia_rectangular.png', dpi=300, bbox_inches='tight')
    # Muestra un mensaje en consola para confirmar que la gráfica fue guardada.
    print("✓ Gráfica 1 guardada: 01_momento_inercia_rectangular.png")
    # Cierra la figura para liberar memoria.
    plt.close()


def grafica_momento_inercia_circular():
    """Gráfica del momento de inercia circular variando el diámetro."""
    diametros = np.linspace(1, 100, 100)
    momentos = [momento_inercia_circular(d) for d in diametros]
    
    plt.figure(figsize=(10, 6))
    plt.plot(diametros, momentos, 'g-', linewidth=2.5)
    plt.xlabel('Diámetro (mm)', fontsize=12)
    plt.ylabel('Momento de Inercia (mm⁴)', fontsize=12)
    plt.title('Momento de Inercia - Sección Circular', fontsize=13, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.fill_between(diametros, momentos, alpha=0.3, color='green')
    
    plt.tight_layout()
    plt.savefig('02_momento_inercia_circular.png', dpi=300, bbox_inches='tight')
    print("✓ Gráfica 2 guardada: 02_momento_inercia_circular.png")
    plt.close()


def grafica_momento_polar_inercia_circular():
    """Gráfica del momento polar de inercia circular variando el diámetro."""
    diametros = np.linspace(1, 100, 100)
    momentos = [momento_polar_inercia_circular(d) for d in diametros]
    
    plt.figure(figsize=(10, 6))
    plt.plot(diametros, momentos, 'm-', linewidth=2.5)
    plt.xlabel('Diámetro (mm)', fontsize=12)
    plt.ylabel('Momento Polar de Inercia (mm⁴)', fontsize=12)
    plt.title('Momento Polar de Inercia - Sección Circular', fontsize=13, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.fill_between(diametros, momentos, alpha=0.3, color='magenta')
    
    plt.tight_layout()
    plt.savefig('03_momento_polar_inercia_circular.png', dpi=300, bbox_inches='tight')
    print("✓ Gráfica 3 guardada: 03_momento_polar_inercia_circular.png")
    plt.close()


def grafica_esfuerzo_normal_rectangular():
    """Gráfica del esfuerzo normal rectangular variando la fuerza."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Gráfica 1: Variando la fuerza
    fuerzas = np.linspace(-1000, 1000, 100)
    base_fija = 20
    altura_fija = 30
    esfuerzos = [esfuerzo_normal_rectangular(f, base_fija, altura_fija) for f in fuerzas]
    
    ax1.plot(fuerzas, esfuerzos, 'c-', linewidth=2.5)
    ax1.axhline(y=0, color='k', linestyle='--', alpha=0.3)
    ax1.axvline(x=0, color='k', linestyle='--', alpha=0.3)
    ax1.set_xlabel('Fuerza (N)', fontsize=11)
    ax1.set_ylabel('Esfuerzo Normal (N/mm²)', fontsize=11)
    ax1.set_title(f'Esfuerzo Normal Rectangular\n(Base={base_fija}mm, Altura={altura_fija}mm)', fontsize=12, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    ax1.fill_between(fuerzas, esfuerzos, alpha=0.3, color='cyan')
    
    # Gráfica 2: Variando el área (base y altura)
    base = np.linspace(10, 100, 50)
    altura = np.linspace(10, 100, 50)
    Base, Altura = np.meshgrid(base, altura)
    Area = Base * Altura
    # Fuerza fija para la visualización
    Esfuerzo = 500 / Area  # 500N de fuerza fija
    
    contour = ax2.contourf(Base, Altura, Esfuerzo, levels=15, cmap='RdYlBu_r')
    ax2.set_xlabel('Base (mm)', fontsize=11)
    ax2.set_ylabel('Altura (mm)', fontsize=11)
    ax2.set_title('Esfuerzo Normal vs Base y Altura\n(Fuerza fija = 500N)', fontsize=12, fontweight='bold')
    cbar = plt.colorbar(contour, ax=ax2)
    cbar.set_label('Esfuerzo (N/mm²)', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('04_esfuerzo_normal_rectangular.png', dpi=300, bbox_inches='tight')
    print("✓ Gráfica 4 guardada: 04_esfuerzo_normal_rectangular.png")
    plt.close()


def grafica_deformacion_barra_circular():
    """Gráfica de la deformación de barra circular."""
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(14, 10))
    
    # Variando la fuerza
    fuerzas = np.linspace(100, 5000, 100)
    longitud_fija = 1000
    diametro_fijo = 20
    modulo_fijo = 210000  # GPa
    deformaciones = [deformacion_barra_circular(f, longitud_fija, diametro_fijo, modulo_fijo) for f in fuerzas]
    
    ax1.plot(fuerzas, deformaciones, 'b-', linewidth=2)
    ax1.set_xlabel('Fuerza (N)', fontsize=10)
    ax1.set_ylabel('Deformación (mm)', fontsize=10)
    ax1.set_title('Deformación vs Fuerza Aplicada', fontsize=11, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    ax1.fill_between(fuerzas, deformaciones, alpha=0.3)
    
    # Variando la longitud
    longitudes = np.linspace(500, 5000, 100)
    fuerza_fija = 1000
    deformaciones = [deformacion_barra_circular(fuerza_fija, l, diametro_fijo, modulo_fijo) for l in longitudes]
    
    ax2.plot(longitudes, deformaciones, 'r-', linewidth=2)
    ax2.set_xlabel('Longitud (mm)', fontsize=10)
    ax2.set_ylabel('Deformación (mm)', fontsize=10)
    ax2.set_title('Deformación vs Longitud', fontsize=11, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    ax2.fill_between(longitudes, deformaciones, alpha=0.3, color='red')
    
    # Variando el diámetro
    diametros = np.linspace(5, 50, 100)
    deformaciones = [deformacion_barra_circular(fuerza_fija, longitud_fija, d, modulo_fijo) for d in diametros]
    
    ax3.plot(diametros, deformaciones, 'g-', linewidth=2)
    ax3.set_xlabel('Diámetro (mm)', fontsize=10)
    ax3.set_ylabel('Deformación (mm)', fontsize=10)
    ax3.set_title('Deformación vs Diámetro', fontsize=11, fontweight='bold')
    ax3.grid(True, alpha=0.3)
    ax3.fill_between(diametros, deformaciones, alpha=0.3, color='green')
    
    # Variando el módulo de elasticidad
    modulos = np.linspace(100000, 300000, 100)
    deformaciones = [deformacion_barra_circular(fuerza_fija, longitud_fija, diametro_fijo, m) for m in modulos]
    
    ax4.plot(modulos, deformaciones, 'm-', linewidth=2)
    ax4.set_xlabel('Módulo de Elasticidad (N/mm²)', fontsize=10)
    ax4.set_ylabel('Deformación (mm)', fontsize=10)
    ax4.set_title('Deformación vs Módulo de Elasticidad', fontsize=11, fontweight='bold')
    ax4.grid(True, alpha=0.3)
    ax4.fill_between(modulos, deformaciones, alpha=0.3, color='magenta')
    
    plt.tight_layout()
    plt.savefig('05_deformacion_barra_circular.png', dpi=300, bbox_inches='tight')
    print("✓ Gráfica 5 guardada: 05_deformacion_barra_circular.png")
    plt.close()


def grafica_momento_torsion_barra_circular():
    """Gráfica del momento de torsión de barra circular."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Gráfica 1: Variando el diámetro
    diametros = np.linspace(5, 100, 100)
    esfuerzo_fijo = 100
    momentos = [momento_torsion_barra_circular(d, esfuerzo_fijo) for d in diametros]
    
    ax1.plot(diametros, momentos, 'b-', linewidth=2.5)
    ax1.set_xlabel('Diámetro (mm)', fontsize=11)
    ax1.set_ylabel('Momento de Torsión (N·mm)', fontsize=11)
    ax1.set_title(f'Momento de Torsión vs Diámetro\n(Esfuerzo cortante = {esfuerzo_fijo} MPa)', fontsize=12, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    ax1.fill_between(diametros, momentos, alpha=0.3)
    
    # Gráfica 2: Variando el esfuerzo cortante
    esfuerzos = np.linspace(10, 500, 100)
    diametro_fijo = 50
    momentos = [momento_torsion_barra_circular(diametro_fijo, e) for e in esfuerzos]
    
    ax2.plot(esfuerzos, momentos, 'r-', linewidth=2.5)
    ax2.set_xlabel('Esfuerzo Cortante (MPa)', fontsize=11)
    ax2.set_ylabel('Momento de Torsión (N·mm)', fontsize=11)
    ax2.set_title(f'Momento de Torsión vs Esfuerzo Cortante\n(Diámetro = {diametro_fijo} mm)', fontsize=12, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    ax2.fill_between(esfuerzos, momentos, alpha=0.3, color='red')
    
    plt.tight_layout()
    plt.savefig('06_momento_torsion_barra_circular.png', dpi=300, bbox_inches='tight')
    print("✓ Gráfica 6 guardada: 06_momento_torsion_barra_circular.png")
    plt.close()


def main():
    print("\n" + "="*60)
    print("GENERANDO GRÁFICAS DE TODOS LOS PROBLEMAS".center(60))
    print("="*60 + "\n")
    
    grafica_momento_inercia_rectangular()
    grafica_momento_inercia_circular()
    grafica_momento_polar_inercia_circular()
    grafica_esfuerzo_normal_rectangular()
    grafica_deformacion_barra_circular()
    grafica_momento_torsion_barra_circular()
    
    print("\n" + "="*60)
    print("¡TODAS LAS GRÁFICAS HAN SIDO GENERADAS EXITOSAMENTE!".center(60))
    print("="*60)
    print("\nArchivos guardados en el directorio actual:")
    print("  01_momento_inercia_rectangular.png")
    print("  02_momento_inercia_circular.png")
    print("  03_momento_polar_inercia_circular.png")
    print("  04_esfuerzo_normal_rectangular.png")
    print("  05_deformacion_barra_circular.png")
    print("  06_momento_torsion_barra_circular.png\n")


if __name__ == "__main__":
    main()
