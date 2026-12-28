import numpy as np
import rebound

from .constants import DAYS_PER_CODE_TIME, G_CODE

VELOCITY_DAY_TO_REBOUND = DAYS_PER_CODE_TIME
LEGACY_ERROR = "Combined PBH gravity and analytic kicks are disabled pending #29."

class NBodySimulation:
    """
    Handles the setup and execution of N-body simulations using REBOUND,
    specifically for simulating the Solar System with an additional PBH.
    Analytic impulse estimates must remain separate from the integration.
    """
    def __init__(self, integrator='whfast', time_step=None):
        """
        Initializes the REBOUND simulation.

        Args:
            integrator (str): The integrator to use ('whfast', 'ias15', etc.).
                              Defaults to 'whfast'.
            time_step (float, optional): The timestep for the integrator, if required
                                         (e.g., for WHFast). Units are yr/(2pi).
                                         Defaults to None (REBOUND might choose one).
        """
        self.sim = rebound.Simulation()
        self.sim.integrator = integrator
        # Maintain a list of labels parallel to sim.particles
        self._particle_labels = []

        # Store for potential reset
        self._integrator = integrator
        self._time_step = time_step

        # Set simulation units (AU, Solar Masses, yr/2pi)
        self.sim.G = G_CODE

        if time_step is not None:
             # Check if integrator requires dt (like whfast)
             if integrator.lower() in ['whfast', 'mercurius']:
                 self.sim.dt = time_step
                 print(f"Set timestep to {time_step} yr/(2pi).")
             else:
                 print(f"Warning: Timestep provided but integrator '{integrator}' might not use a fixed dt.")
        elif integrator.lower() in ['whfast', 'mercurius']:
             # Default timestep for WHFast if none provided (adjust as needed)
             default_dt = 0.001 # yr/(2pi) - corresponds to ~0.06 years
             self.sim.dt = default_dt
             print(f"Using default timestep {default_dt} yr/(2pi) for {integrator}.")

        print(f"Initialized REBOUND simulation with {integrator} integrator (G={self.sim.G:.4f}).")

    def get_simulation_time(self):
        """
        Gets the current simulation time.

        Returns:
            float: The current simulation time in years.
        """
        return self.sim.t / (2 * np.pi)

    def add_solar_system(self, date=None):
        """
        Adds the major Solar System bodies (Sun + 8 planets) to the simulation.
        Uses REBOUND's built-in function which sources data from JPL Horizons.

        Args:
            date (str, optional): The date for which to fetch the initial conditions
                                  in 'YYYY-MM-DD HH:MM' format. Defaults to REBOUND's
                                  default (often J2000.0).
        """
        print(f"Adding Solar System bodies for date: {date or 'default'}...")
        try:
            # Ensure simulation time is 0 before adding bodies at a specific date
            # This is crucial as add_solar_system sets t=0 internally based on the date
            if not np.isclose(self.sim.t, 0.0):
                 print(f"Warning: Simulation time is {self.get_simulation_time():.4f} years. "
                       "REBOUND's add_solar_system will reset time based on the provided date. "
                       "Ensure this is intended.")
                 # If adding bodies *after* some evolution, manual addition is needed.

            self.sim.add_solar_system(date=date)
            # Assign labels for easier access (rebound usually assigns names like 'Sun', 'Jupiter', etc.)
            self._particle_labels = []
            for p in self.sim.particles:
                 # Attempt to get name from REBOUND's hash/name
                 try:
                     name = str(p.name) if p.name else f"particle_{p.index}"
                 except Exception:
                     name = f"particle_{p.index}"
                 self._particle_labels.append(name)
            print(f"Successfully added {self.sim.N} particles (Sun and planets). Current time: {self.get_simulation_time():.4f} years.")
        except Exception as e:
            print(f"Error adding Solar System bodies: {e}")
            # Consider fallback or raising the error

    def add_pbh(self, mass, position, velocity, label="PBH"):
        """
        Adds a Primordial Black Hole (PBH) or any custom particle to the simulation.

        Args:
            mass (float): Mass of the PBH (in Solar masses).
            position (list or np.ndarray): Initial position [x, y, z] (in AU).
            velocity (list or np.ndarray): Initial velocity [vx, vy, vz] (in AU / (year / 2pi)).
                                          Note the velocity units required by REBOUND.
            label (str): A label for the particle. Defaults to "PBH".
        """
        if len(position) != 3 or len(velocity) != 3:
            raise ValueError("Position and velocity must be 3D vectors.")

        print(f"Adding particle '{label}' with mass {mass:.2e} M_sun...")
        # REBOUND's add() doesn't accept 'label' kwarg; store label in parallel list
        self.sim.add(m=mass, x=position[0], y=position[1], z=position[2],
                     vx=velocity[0], vy=velocity[1], vz=velocity[2])
        self._particle_labels.append(label)
        print(f"Particle '{label}' added. Total particles: {self.sim.N}")

    def run_simulation(self, duration):
        """
        Runs the simulation for a specified duration from the current time.

        Args:
            duration (float): The total time to simulate (in years).
        """
        # Convert duration from years to REBOUND's time unit (years / 2pi)
        rebound_time_duration = duration * 2 * np.pi
        current_rebound_time = self.sim.t
        target_rebound_time = current_rebound_time + rebound_time_duration

        current_time_years = current_rebound_time / (2 * np.pi)
        target_time_years = target_rebound_time / (2 * np.pi)

        print(f"Running simulation from t={current_time_years:.4f} years for {duration:.4f} years (until t={target_time_years:.4f} years)...")
        self.sim.integrate(target_rebound_time)
        final_time_years = self.sim.t / (2 * np.pi)
        print(f"Simulation finished at t={final_time_years:.4f} years.")

    def integrate_to_time(self, target_time_years):
        """
        Integrates the simulation precisely to a specified target time.

        Args:
            target_time_years (float): The absolute time to integrate to (in years).
        """
        target_rebound_time = target_time_years * 2 * np.pi
        current_rebound_time = self.sim.t
        current_time_years = current_rebound_time / (2 * np.pi)

        if target_rebound_time < current_rebound_time:
             print(f"Warning: Target time {target_time_years:.4f} years is before current time {current_time_years:.4f} years. No integration performed.")
             return

        if np.isclose(target_rebound_time, current_rebound_time):
             print(f"Simulation already at target time {target_time_years:.4f} years.")
             return

        print(f"Integrating simulation from t={current_time_years:.4f} years to t={target_time_years:.4f} years...")
        self.sim.integrate(target_rebound_time, exact_finish_time=1) # Use exact_finish_time=1 for precision
        final_time_years = self.sim.t / (2 * np.pi)
        # Check if integration reached the target time accurately
        if not np.isclose(self.sim.t, target_rebound_time):
             print(f"Warning: Integration finished at t={final_time_years:.4f} years, slightly different from target {target_time_years:.4f} years.")
        else:
             print(f"Integration finished precisely at t={final_time_years:.4f} years.")

    def _label_of(self, index):
        """
        Resolves the label for particle `index` from the parallel `_particle_labels` list.

        REBOUND particles carry no label attribute (rebound 5.x rejects an `add(label=)`
        kwarg), so `_particle_labels` is the only source of truth and MUST stay
        index-aligned with `sim.particles`: every `self.sim.add(...)` must be paired
        with a `_particle_labels` append. This guard warns loudly on desynchronization
        instead of silently mislabeling particles (review finding on PR #21 / issue #52).
        """
        if len(self._particle_labels) != self.sim.N:
            if not getattr(self, "_label_desync_warned", False):
                print(f"Warning: particle label list out of sync ({len(self._particle_labels)} labels "
                      f"for {self.sim.N} particles) — labels may be wrong. Every sim.add() must be "
                      f"paired with a _particle_labels append.")
                self._label_desync_warned = True
        else:
            self._label_desync_warned = False
        return self._particle_labels[index] if index < len(self._particle_labels) else f"particle_{index}"

    def get_particle_state(self, label):
         """
         Gets the state vector (position, velocity) for a particle by its label.

         Args:
             label (str): The label of the particle to find.

         Returns:
             tuple: A tuple containing (position, velocity) as numpy arrays (AU, AU/(yr/2pi)),
                    or (None, None) if the particle is not found.
         """
         for i, p in enumerate(self.sim.particles):
             if self._label_of(i) == label:
                 pos = np.array([p.x, p.y, p.z])
                 vel = np.array([p.vx, p.vy, p.vz])
                 return pos, vel
         print(f"Warning: Particle with label '{label}' not found.")
         return None, None

    def apply_analytic_kick(self, pbh_label, target_body_label):
        """Reject combined forcing before integrating or mutating a particle."""
        raise RuntimeError(LEGACY_ERROR)

    def get_particle_data(self):
        """
        Retrieves the current state (positions, velocities, masses, labels) of all particles.

        Returns:
            list: A list of dictionaries, where each dictionary contains the
                  data for one particle ('label', 'mass', 'position', 'velocity').
                  Positions are in AU, velocities in AU/(year / 2pi).
        """
        particles_data = []
        for i, p in enumerate(self.sim.particles):
            # REBOUND particles have no label attribute; resolve from the tracked list
            label = self._label_of(i)
            data = {
                'index': i,
                'label': label,
                'mass': p.m,
                'position': np.array([p.x, p.y, p.z]), # Return as numpy arrays
                'velocity': np.array([p.vx, p.vy, p.vz]) # Return as numpy arrays
            }
            particles_data.append(data)
        return particles_data


if __name__ == "__main__":
    print("For the offline baseline example run python -m src.simulation_runner")
