import java.util.Locale;

/**
 * Practica 07 - Estimacion de PI con Monte Carlo (version Java).
 * Ejecutar sin compilar:  java MonteCarloPi.java   (JDK 11 o superior)
 *
 * Usa el generador SplitMix64 implementado a mano, identico al de
 * monte_carlo_pi.py, para que con la misma semilla ambos generen la MISMA secuencia.
 */
public class MonteCarloPi {

    static final long SEED = 42L;
    static final int[] TAMANOS = {1_000, 10_000, 100_000, 1_000_000};

    static long estado;

    static long siguienteLong() {
        estado += 0x9E3779B97F4A7C15L;
        long z = estado;
        z = (z ^ (z >>> 30)) * 0xBF58476D1CE4E5B9L;
        z = (z ^ (z >>> 27)) * 0x94D049BB133111EBL;
        return z ^ (z >>> 31);
    }

    static double siguienteDouble() {
        return (siguienteLong() >>> 11) * 0x1.0p-53;
    }

    /** Devuelve Nc para n puntos con la semilla dada. */
    static long montecarlo(int n, long semilla) {
        estado = semilla;
        long nc = 0;
        for (int i = 0; i < n; i++) {
            double x = siguienteDouble();
            double y = siguienteDouble();
            if (x * x + y * y <= 1.0) nc++;
        }
        return nc;
    }

    static String fmt(long n) {
        return String.format(Locale.ROOT, "%,d", n).replace(',', ' ');
    }

    static void linea(String s) { System.out.println(s); }

    public static void main(String[] args) {
        linea("==========================================================================");
        linea(" PRACTICA 07 - ESTIMACION DE PI CON MONTE CARLO (JAVA)");
        linea(String.format(Locale.ROOT, " Semilla = %d  |  PI real = %.12f", SEED, Math.PI));
        linea("==========================================================================");

        double[] errores = new double[TAMANOS.length];
        double[] pis = new double[TAMANOS.length];
        double[] tiempos = new double[TAMANOS.length];

        linea("\nTABLA DE RESULTADOS\n");
        String sep = "+-------------+-----------+--------------+-----------------+---------------+";
        linea(sep);
        linea("|      N      |    Nc     | PI estimado  | Error absoluto  |  Tiempo Java  |");
        linea(sep);
        for (int i = 0; i < TAMANOS.length; i++) {
            int n = TAMANOS[i];
            long t0 = System.nanoTime();
            long nc = montecarlo(n, SEED);
            double ms = (System.nanoTime() - t0) / 1e6;
            pis[i] = 4.0 * nc / n;
            errores[i] = Math.abs(pis[i] - Math.PI);
            tiempos[i] = ms;
            linea(String.format(Locale.ROOT, "| %11s | %9d | %12.6f | %15.6f | %10.2f ms |",
                    fmt(n), nc, pis[i], errores[i], ms));
        }
        linea(sep);

        linea("\nANALISIS CON VARIAS SEMILLAS (10 ejecuciones por tamano)\n");
        String sep2 = "+-------------+--------------+---------------+---------------+----------------+";
        linea(sep2);
        linea("|      N      | Error medio  | Error minimo  | Error maximo  | Desv. teorica  |");
        linea(sep2);
        double p = Math.PI / 4;
        for (int k = 0; k < 3; k++) {
            int n = TAMANOS[k];
            double suma = 0, min = Double.MAX_VALUE, max = 0;
            for (long s = 1; s <= 10; s++) {
                double e = Math.abs(4.0 * montecarlo(n, s) / n - Math.PI);
                suma += e;
                min = Math.min(min, e);
                max = Math.max(max, e);
            }
            double teorico = 4 * Math.sqrt(p * (1 - p)) / Math.sqrt(n);
            linea(String.format(Locale.ROOT, "| %11s | %12.6f | %13.6f | %13.6f | %14.6f |",
                    fmt(n), suma / 10, min, max, teorico));
        }
        linea(sep2);

        int mejor = 0;
        for (int i = 1; i < TAMANOS.length; i++) if (errores[i] < errores[mejor]) mejor = i;
        linea("\nCONCLUSIONES (segun los datos de esta ejecucion)\n");
        linea(String.format(Locale.ROOT, " 1. Mejor aproximacion con N = %s: PI ~ %.6f (error %.6f).",
                fmt(TAMANOS[mejor]), pis[mejor], errores[mejor]));
        linea(" 2. El error baja aprox. como 1/sqrt(N): 100 veces mas puntos => ~10 veces menos error,");
        linea("    pero en una ejecucion puntual no esta garantizado (ver tabla de semillas).");
        linea(" 3. El tiempo crece casi linealmente con N: mas precision = mayor costo computacional.");
        linea(" 4. Compara Nc y PI con la salida de monte_carlo_pi.py: deben ser identicos.\n");
    }
}
