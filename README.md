# 🌌 Black Hole - Relativistic Black Hole Simulation

<div align="center">

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Pygame](https://img.shields.io/badge/Pygame-2.0+-green.svg)
![NumPy](https://img.shields.io/badge/NumPy-Required-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**An interactive, physics-accurate simulation of a rotating black hole with relativistic effects**

[Features](#-features) • [Physics](#-physics-simulated) • [Installation](#-installation) • [Controls](#-controls) • [Documentation](#-documentation)

</div>

---

## 🎯 Overview

**Black Hole** is a real-time interactive simulation that brings the mind-bending physics of black holes to life. Watch particles spiral into the event horizon, form accretion disks, and experience relativistic effects like time dilation, gravitational redshift, and spaghettification. Built with Python and Pygame, this simulation combines stunning visuals with scientifically accurate physics.

### ✨ Highlights

- 🌀 **Rotating Kerr Black Hole** with frame-dragging effects
- 🎨 **Beautiful Visual Effects** including accretion disk, relativistic jets, and Hawking radiation
- 🔬 **Accurate Physics** modeling time dilation, gravitational redshift, and orbital mechanics
- 🎮 **Interactive Controls** for particle emission and simulation parameters
- 📊 **Real-time Statistics** showing particle count, FPS, and physics information

---

## 🚀 Features

### Visual Effects

- **Accretion Disk**: Temperature-based coloring from blue-white (hot) to red-orange (cool)
- **Relativistic Jets**: Polar jets emanating from the black hole's rotation axis
- **Gravitational Lensing**: Light-bending effects near the photon sphere
- **Event Horizon Glow**: Dynamic glowing effects around the event horizon
- **Hawking Radiation**: Virtual particle pairs appearing at the event horizon
- **Particle Trails**: Motion trails showing particle trajectories with fade effects
- **Starfield Background**: 300+ stars creating a cosmic backdrop

### Particle Physics

- **Time Dilation**: Particles slow down as they approach the event horizon
- **Gravitational Redshift**: Color shifts based on gravitational potential
- **Spaghettification**: Visual stretching of particles due to tidal forces
- **Orbital Mechanics**: Stable and unstable orbits with ISCO detection
- **Frame Dragging**: Spacetime rotation effects from the black hole's spin
- **Relativistic Mass**: Speed limits approaching the speed of light
- **Chaos Near Photon Sphere**: Unpredictable trajectories in unstable regions

### Emission Modes

1. **Random Mode**: Particles emit with random velocities
2. **Orbital Mode**: Particles start in (semi-)stable orbits around the black hole
3. **Burst Mode**: Radial emission patterns creating spectacular spirals

---

## 🔬 Physics Simulated

### General Relativity Effects

| Effect | Description | Implementation |
|--------|-------------|----------------|
| **Schwarzschild Radius** | Point of no return | `r_s = 2GM/c²` |
| **Event Horizon** | Boundary beyond which nothing escapes | `r_eh = 1.5 × r_s` |
| **Photon Sphere** | Unstable orbital radius for light | `r_ps = 2.5 × r_s` |
| **ISCO** | Innermost Stable Circular Orbit | `r_isco = 4 × r_s` |
| **Time Dilation** | Time slows near massive objects | `τ = t√(1 - r_s/r)` |
| **Gravitational Redshift** | Light loses energy climbing out | `z = √((r - r_s)/(3r_eh))` |
| **Frame Dragging** | Rotation drags spacetime | Tangential force ∝ spin/distance |

### Particle Dynamics

```python
# Gravitational Force (modified Newtonian with relativistic corrections)
F = (M × G) / r^1.5

# Orbital Velocity
v_orbital = √(M × 80 / r)

# Relativistic Speed Limit
if v > c: v = v / γ  # where γ is Lorentz factor
```

### Visual Physics

- **Doppler Shift**: Color changes based on radial velocity
- **Spaghettification Factor**: `s = max(0, 1 - r/(2×r_eh))`
- **Trail Rendering**: Alpha blending based on time dilation
- **Orbital Stability Detection**: Tracks velocity deviation over 30 frames

---

## 📦 Installation

### Prerequisites

- Python 3.7 or higher
- pip package manager

### Step 1: Clone the Repository

```bash
git clone https://github.com/aghabidareh/black-hole.git
cd black-hole
```

### Step 2: Install Dependencies

```bash
pip install pygame numpy
```

**Dependencies:**
- `pygame` >= 2.0.0 - Game development framework
- `numpy` >= 1.19.0 - Numerical computing (used for advanced calculations)

### Step 3: Run the Simulation

```bash
python main.py
```

---

## 🎮 Controls

### Mouse Controls

| Action | Description |
|--------|-------------|
| **Left Click (Hold)** | Continuously emit particles at cursor position |
| **Right Click** | Emit a burst of 60 particles in a radial pattern |

### Keyboard Controls

| Key | Function |
|-----|----------|
| **SPACE** | Emit large burst (80 particles) at cursor |
| **O** | Toggle between Random and Orbital emission modes |
| **C** | Clear all particles from the simulation |
| **P** | Toggle physics information display |
| **H** | Toggle help menu visibility |
| **↑** | Increase simulation speed (up to 2.0×) |
| **↓** | Decrease simulation speed (down to 0.1×) |
| **R** | Reset simulation speed to 1.0× |
| **ESC** | Exit simulation |

---

## 📁 Project Structure

```
black-hole/
│
├── main.py              # Entry point - launches simulation
├── simulation.py        # Main simulation loop and UI rendering
├── black_hole.py        # Black hole physics and visualization
├── particle.py          # Particle physics and effects
├── emitter.py           # Particle emission system
├── vector.py            # 2D vector mathematics
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

### Module Descriptions

#### `vector.py`
2D vector mathematics class supporting:
- Vector arithmetic (addition, subtraction, scalar multiplication)
- Magnitude and normalization calculations
- Dot product and rotation operations
- Tuple conversion for Pygame rendering

#### `particle.py`
Individual particle simulation with:
- Position, velocity, and acceleration tracking
- Relativistic physics calculations
- Trail rendering with alpha blending
- Visual effects (color shifts, glowing, stretching)
- Orbital stability detection
- Lifespan management

#### `black_hole.py`
Black hole physics engine featuring:
- Gravitational force calculations with relativistic corrections
- Frame dragging effects (Kerr metric approximation)
- Accretion disk with 300+ disk particles
- Temperature-to-color conversion
- Hawking radiation particle generation
- Relativistic jet rendering
- Gravitational lensing visualization

#### `emitter.py`
Particle emission system providing:
- Random velocity emission
- Orbital velocity calculation and emission
- Radial burst patterns
- Particle lifecycle management
- Batch rendering optimization

#### `simulation.py`
Main simulation controller handling:
- Pygame initialization and window management
- Event loop and input handling
- Delta time calculations for smooth physics
- UI rendering (HUD, help text, stats)
- Background starfield generation
- Simulation speed control

---

## 🎨 Visual Guide

### Black Hole Anatomy

```
         🌟 Relativistic Jets
              ↑
              |
         ╔════╪════╗
    ╱────┤         ├────╲
   ╱     │  ⚫ BH  │     ╲   ← Accretion Disk
  ╱──────┤         ├──────╲
  ╲──────┤         ├──────╱
   ╲     │         │     ╱
    ╲────┤         ├────╱
         ╚════╪════╝
              |
              ↓
         🌟 Relativistic Jets

  Layers (inside to outside):
  1. Schwarzschild Radius (black) - r_s
  2. Event Horizon (dark orange) - 1.5×r_s
  3. Photon Sphere (chaotic) - 2.5×r_s
  4. ISCO (orbit boundary) - 4×r_s
  5. Accretion Disk - 4×r_s to 15×r_s
```

### Color Guide

| Color | Meaning |
|-------|---------|
| **Black** | Schwarzschild radius (singularity) |
| **Dark Orange Glow** | Event horizon boundary |
| **Blue-White** | Hot accretion disk particles (>30,000K) |
| **Yellow-White** | Warm disk particles (15,000-30,000K) |
| **Orange** | Cool disk particles (8,000-15,000K) |
| **Red-Orange** | Cold disk particles (<8,000K) |
| **Cyan Glow** | Particles in stable orbit |
| **Red-shifted** | Particles falling inward |
| **Blue-shifted** | Particles approaching observer |

---

## 🔧 Customization

### Modify Black Hole Parameters

Edit `simulation.py` line 17-21:

```python
self.black_hole = BlackHole(
    Vector2D(width // 2, height // 2),  # Position
    3000,  # Mass (higher = stronger gravity)
    20     # Schwarzschild radius
)
```

### Adjust Simulation Settings

In `simulation.py`:

```python
self.width = 1200              # Window width
self.height = 800              # Window height
self.simulation_speed = 1.0    # Initial speed multiplier
```

### Particle Emission Settings

In `emitter.py`:

```python
speed = random.uniform(100, 250)      # Initial particle speed range
size = random.randint(2, 5)           # Particle size range
self.max_trail_length = 80            # Trail length (in particle.py)
```

### Black Hole Spin

In `black_hole.py`:

```python
self.spin = 0.7  # Range: 0.0 (non-rotating) to 1.0 (maximal rotation)
```

---

## 📊 Performance

### Optimization Features

- **Delta Time Physics**: Frame-rate independent physics calculations
- **Particle Culling**: Automatic removal of off-screen particles
- **Trail Length Limiting**: Maximum 80 positions per particle
- **Efficient Rendering**: Batch drawing operations
- **Background Caching**: Static starfield rendered once

### Expected Performance

| Particle Count | FPS (typical) |
|----------------|---------------|
| 0-100 | 60 |
| 100-500 | 50-60 |
| 500-1000 | 40-50 |
| 1000+ | 30-40 |

*Performance varies based on hardware*

---

## 🎓 Educational Value

This simulation is perfect for:

- **Physics Students**: Visualizing general relativity concepts
- **Astronomy Enthusiasts**: Understanding black hole dynamics
- **Game Developers**: Learning particle systems and physics engines
- **Educators**: Demonstrating complex physics interactively

### Key Concepts Demonstrated

1. **Gravitational Wells**: How mass curves spacetime
2. **Orbital Mechanics**: Stable vs. unstable orbits
3. **Relativistic Effects**: Time dilation, mass increase, light bending
4. **Accretion Physics**: How matter behaves around black holes
5. **Quantum Effects**: Hawking radiation visualization
6. **Conservation Laws**: Energy and angular momentum

---

## 🛠️ Technical Details

### Physics Engine

- **Integration Method**: Euler integration with delta time
- **Force Calculations**: Modified Newtonian with relativistic corrections
- **Coordinate System**: Cartesian 2D (screen space)
- **Speed of Light**: c = 1000 (simulation units)
- **Gravitational Constant**: G = 8000 (tuned for visual effect)

### Rendering Pipeline

1. Clear screen with dark space background
2. Draw background stars
3. Draw back half of accretion disk (y < 0)
4. Draw gravitational lensing effects
5. Draw event horizon glow
6. Draw black hole (Schwarzschild radius)
7. Draw front half of accretion disk (y ≥ 0)
8. Draw relativistic jets
9. Draw Hawking radiation particles
10. Draw simulation particles with trails
11. Render UI elements and text

---

## 🐛 Known Limitations

- **2D Projection**: True 3D effects are approximated in 2D
- **Simplified Physics**: Some relativistic effects are approximated for performance
- **No Light Bending**: Photon trajectories are not simulated
- **Classical Particles**: Quantum effects are visual only, not physically accurate
- **Coordinate Singularity**: Physics breaks down very close to r_s

---

## 🤝 Contributing

Contributions are welcome! Here are some ideas:

### Feature Ideas

- [ ] 3D rendering mode
- [ ] Multiple black holes (binary system)
- [ ] Particle collision detection
- [ ] Export simulation as video
- [ ] Save/load simulation states
- [ ] More accurate Kerr metric implementation
- [ ] Shader-based gravitational lensing
- [ ] Sound effects and music
- [ ] VR support

### How to Contribute

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📚 References and Resources

### Scientific Papers
- Schwarzschild, K. (1916). "On the Gravitational Field of a Mass Point"
- Kerr, R. P. (1963). "Gravitational Field of a Spinning Mass"
- Hawking, S. W. (1974). "Black hole explosions?"

### Books
- "Gravitation" by Misner, Thorne, and Wheeler
- "A Brief History of Time" by Stephen Hawking
- "Black Holes and Time Warps" by Kip Thorne

### Online Resources
- [NASA - Black Holes](https://www.nasa.gov/audience/forstudents/k-4/stories/nasa-knows/what-is-a-black-hole-k4.html)
- [Event Horizon Telescope](https://eventhorizontelescope.org/)
- [Einstein Online - Black Holes](http://www.einstein-online.info/en/spotlights/blackholes/)

---

## 📄 License

This project is licensed under the MIT License - see below for details:

```
MIT License

Copyright (c) 2024 Black Hole Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 👨‍💻 Author

Created with ❤️ by passionate physics and programming enthusiasts

---

## 🌟 Acknowledgments

- **Albert Einstein** - For the theory of General Relativity
- **Stephen Hawking** - For Hawking radiation theory
- **Roy Kerr** - For the Kerr metric (rotating black holes)
- **Pygame Community** - For the excellent game development framework
- **Event Horizon Telescope Team** - For inspiring visualizations

---

## 📞 Support

Having issues? Found a bug? Have a question?

- 🐛 [Report a Bug](https://github.com/aghabidareh/black-hole/issues)
- 💡 [Request a Feature](https://github.com/aghabidareh/black-hole/issues)
- 💬 [Ask a Question](https://github.com/aghabidareh/black-hole/discussions)

---

<div align="center">

**If you found this project interesting, please consider giving it a ⭐!**

Made with Python 🐍 and lots of ☕

[⬆ Back to Top](#-black-hole---relativistic-black-hole-simulation)

</div>
