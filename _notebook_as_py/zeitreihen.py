# ---
# jupyter:
#   jupytext:
#     comment_magics: false
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.18.1
#   kernelspec:
#     display_name: Python 3 (ipykernel)
#     language: python
#     name: python3
# ---

# %% [markdown] slideshow={"slide_type": "skip"}
# **Anmerkungen zur Bedienung der interaktiven Präsentation**
#
# - Diese Präsentation ist als interaktive [Rise](https://rise.readthedocs.io/en/latest/) Präsentation konzeptioniert.
# - Die interaktive Präsentation kann mittels der Navigationspfeile unten rechts oder wie folgt bedient werden:
#     - `Leertaste`: Eine Folie weiter.
#     - `Hochstelltaste + Leertaste`: Eine Folie zurück.
#     - `Strg + Enter`: Laden eines interaktiven Plots.
#     - `Alt + r`: Aktivieren bzw. Deaktivieren der Präsentation.
#     - Falls ein interaktive Plot bei Ausführung einer Code Zelle nicht richtig positioniert ist, deaktiviere und aktiviere Sie die Präsentation indem sie zwei Mal `Alt + r` drücken.

# %% [markdown] slideshow={"slide_type": "slide"}
#

# %% [markdown] slideshow={"slide_type": "slide"}
# <div align="center" style="font-size:60px;">
# Einführung in Zeitreihenprozesse
# <br><br>
# Prof. Dr. Fabian Spanhel
# <div/>
#     
# <div align="left" style="font-size:16px;">
# <div/>
#
#

# %% [markdown] slideshow={"slide_type": "slide"}
# # Einführung und Motivation

# %% [markdown] slideshow={"slide_type": "fragment"}
# <div style="display: flex; align-items: center; margin-top: -20px;">
#   <div style="flex: 2; padding: 0px;">
#      <img src="./figures/inflation.png" alt="Inflationsrate" style="width: 4200px; height: 620px;"/>
#   </div>
#   <div style="flex: 30; padding: 100px; font-size: 25px;">
#     <ol style="margin: 0; padding: 0">
#       <li>Die <strong>Inflationsrate</strong> ist die prozentuale Veränderung der Verbraucherpreise zum Vorjahresmonat.</li>
#       <li>Aufgrund mehrerer Krisen ist die <strong>Inflationsrate</strong> seit 2 Jahren auf den höchsten Stand seit der Wiedervereinigung gestiegen (Stand: Ende 2022).</li>
#       <li>Wie können wir die Inflationsrate vorhersagen? </li>
#     </ol>
#   </div>
# </div>

# %% [markdown] slideshow={"slide_type": "slide"}
# **Was ist eine Zeitreihe?**
# <br><br>
#
# Im Folgenden, sei $T \in \mathbb{Z}$.
#
# Wenn wir von einer (diskreten) Zeitreihe sprechen, können damit zwei verschiedene Begriffe gemeint sein:
# <blockquote style="width: auto; background-color: 
#                    lightyellow; color: black; 
#                    margin: 70px; 
#                    padding: 20px; 
#                    border: 3px solid #ccc;
#                    margin-bottom: 0px;
#                    margin-top: 60px
#                    ">
# <!--
# 1. Eine Zeitreihe ist eine Abfolge von Daten $(y_t)_{t=1,...,T}$, die in zeitlicher Reihenfolge angeordnet sind.
# <br><br>
# 2. Eine Zeitreihe ist ein stochastischer Prozess $(Y_t)_{t\in \mathbb{Z}}$, d.h., ein Folge von Zufallsvariablen mit einem Index $t$, der für Zeitpunkte steht.
# -->
# <ol style="margin: 20; padding: 0">
#     <li>Eine Zeitreihe ist eine <strong>Abfolge von Daten</strong> $(y_t)_{t=1,...,T}$, die in zeitlicher Reihenfolge angeordnet sind.</li>
#     <li>Eine Zeitreihe ist ein <strong>stochastischer Prozess</strong> $(Y_t)_{t\in \mathbb{Z}}$, d.h., ein Folge von Zufallsvariablen mit einem Index $t$, der für Zeitpunkte steht.</li>
# </ol>
# </blockquote>
#
#

# %% [markdown] slideshow={"slide_type": "fragment"}
# **Die Verbindung zwischen 1. und 2. ergibt sich dadurch, dass Daten $(y_t)_{t=1,...,T}$ in 1. als eine Stichprobe eines zugrunde liegenden stochastischen Prozesses $(Y_t)_{t\in \mathbb{Z}}$ in 2. aufgefasst werden.**

# %% [markdown] slideshow={"slide_type": "slide"}
# **Illustration des Zusammenhangs zwischen Zeitreihendaten und -prozess**

# %% hide_input=false slideshow={"slide_type": "fragment"}
%matplotlib ipympl
from plv.plot import data_vs_process
data_vs_process(figsize=(14, 6.5))

# %% [markdown] slideshow={"slide_type": "slide"}
# # Kovarianz-Stationarität und -Ergodizität

# %% [markdown] slideshow={"slide_type": "fragment"}
# <br>
#
# - Für die statistische Analyse und Modellierung von Zeitreihen müssen Annahmen getroffen werden, da in der Praxis meist nur eine Realisierung des datengenerierenden Prozesses vorliegt.
#
# <!--
# - Neben Ergodizität ist Stationarität eine bedeutende Eigenschaft eines stochastischen Prozesses.
# -->
# <!-- - Es gibt zwei Definition von Stationarität, die Klasse der stochastischen Prozess einschränken.
# -->
# - Wir konzentieren uns zuerst auf die sogenannte **schwache Stationarität** bzw. **Kovarianz-Stationarität**.

# %% [markdown] slideshow={"slide_type": "fragment"}
# <blockquote style="width: auto; background-color: 
#                    lightyellow; color: black; 
#                    margin: 70px; 
#                    padding: 20px; 
#                    border: 3px solid #ccc;
#                    margin-bottom: 0px;
#                    margin-top: 10px
#                    ">
# Definition: (<strong>Schwache Stationarität</strong>)<br>
# Ein stochastischer Prozess $(Y_t)_{t\in \mathbb{Z}}$ ist schwach stationär $:\!\!\iff$
# <br><br>
# 1. $E[Y_t] = \mu \in \mathbb{R}$ <br>
# 2. $Cov[Y_t, Y_{t-h}] = \gamma(h) \in \mathbb{R}$
# <br><br>
# für alle $t, h \in \mathbb{Z}$.
# </blockquote>

# %% [markdown] slideshow={"slide_type": "slide"}
# **Der einfachste schwache stationäre Prozess**
# <br><br>
#
# <blockquote style="width: auto; background-color: 
#                    lightyellow; color: black; 
#                    margin: 70px; 
#                    padding: 20px; 
#                    border: 3px solid #ccc
#                    ">
# Definition: (<strong>Weißes Rauschen</strong>)<br>
# $(U_t)_{t\in \mathbb{Z}}$ ist Weißes Rauschen $:\!\!\iff$ Für alle $t, h \in \mathbb{Z}$, mit $t\neq h$ gilt:
# <br>
#
# 1. $E[U_t] = 0$
# 2. $Var[U_t] = \sigma^2_U \in \mathbb{R}$
# 3. $Cov[U_t, U_h] = 0$
# </blockquote>

# %% [markdown] slideshow={"slide_type": "slide"}
# **Warum brauchen wir Schwache Stationarität?**

# %% [markdown] slideshow={"slide_type": "fragment"}
# - Wenn wir zu einem Zeitpunkt $t$ mehrere unabhängige Realisierungen $(y_{t,1}, \ldots, y_{t, N})$ der Zufallsvariable $Y_t$ beobachten könnten, könnten wir den Erwartungswert $E[Y_t]$ durch $\bar{Y}_{t, N} := \frac{1}{N}\sum_{i=1}^N Y_{t,i}$ schätzen.
# - Unter Regularitätsannahmen gilt dann, $\bar{Y}_{t, N} \stackrel{a.s.}{\to} E[Y_t]$ für $N \to \infty$, d.h., $\bar{Y}_{t, N}$ konvergiert fast sicher gegen $E[Y_t]$.

# %% [markdown] slideshow={"slide_type": "fragment"}
# - In der Praxis beobachten wird zu einem Zeitpunkt aber nur eine Realisierung, d.h, wir haben die Daten 
#
# $$(y_1, \ldots, y_T) := (y_{1,1}, \ldots, y_{T, 1})$$
#
# - Um den Erwartungwert $E[Y_t]$ der Zufallsvariable $Y_t$ eines nicht schwach stationären Prozess zu schätzen, können wir nur die eine Beobachtung $\bar{Y}_{t, 1} = Y_t$ benutzen.

# %% [markdown] slideshow={"slide_type": "fragment"}
# - Was für eine Bedeutung hat $\bar{Y}_T := \frac{1}{T}\sum_{t=1}^TY_t$, der Mittelwert **über die Zeit**?
# - Ohne Schwache Stationarität kann man zwar $\bar{Y}_T$ berechnen, aber was das bedeutet ist unklar.
# - Wenn $E[Y_t]$ aber nicht von der Zeit abhängt, könnte dann $\bar{Y}_T := \frac{1}{T}\sum_{t=1}^TY_t \stackrel{a.s.}{\to} E[Y_t]$ für $T \to \infty$ gelten? Also können wir den zeitkonstanten Erwartungswert **zu einem Zeitpunkt** mit dem Mittelwert **über die Zeit** schätzen?

# %% [markdown] slideshow={"slide_type": "slide"}
# Beispiel: 
# Sei $(Y_t)_{t\in \mathbb{Z}}$  definiert durch
# $$
# Y_t =
# \begin{cases}
# -1, & \text{wenn } t \text{ gerade ist},\\[6pt]
#  1, & \text{wenn } t \text{ ungerade ist}.
# \end{cases}
# $$
# Dann ist 
# $$
# E[Y_t] =
# \begin{cases}
# -1, & \text{wenn } t \text{ gerade ist},\\[6pt]
#  1, & \text{wenn } t \text{ ungerade ist}.
# \end{cases}
# $$
# aber $\bar{Y}_T \stackrel{a.s.}{\to} 0$.

# %% [markdown] slideshow={"slide_type": "slide"}
# $Cov[Y_t, Y_{t-h}] = \gamma(h) \in \mathbb{R}$ für alle $t, h \in \mathbb{Z}$ ist notwendig, damit
#
# $$
# \hat{\rho}(h)
# = \displaystyle \sum_{t=h+1}^{T} (Y_t - \bar{Y})(Y_{t-h} - \bar{Y})
# $$
#
# fast sicher gegen $Cov[Y_t,Y_{t-h}]$ konvergiert für $T \to \infty$.

# %% [markdown] slideshow={"slide_type": "slide"}
# Ohne Schwache Stationarität kann man zwar $\hat{\rho}(h)$ berechnen, aber was das bedeutet ist unklar. In diesem Fall kann der Verlauf von $(\hat{\rho}_h)_{h\in \mathbb{N}}$ aber Hinweise auf die Gründe des Nichtvorliegens von Schwacher Stationarität geben:
# - Wenn die Zeitreihe einen Trend aufweist, sind die Autokorrelationen für kleine Lags tendenziell groß und positiv.
# - Wenn die Zeitreihe saisonale Muster hat, sind die Autokorrelationen bei den saisonalen Lags größer (also bei Vielfachen der saisonalen Periode).
# - Wenn sowohl ein Trend als auch saisonale Muster vorhanden sind, beobachten wir eine Kombination dieser Effekte.
#
#

# %% [markdown] slideshow={"slide_type": "slide"}
# **Achtung**: Schwache Stationarität ist **notwendig**, damit $\bar{Y} \stackrel{a.s.}{\to} E[Y_t]$ und $\rho(h) \stackrel{a.s.}{\to} Cov[Y_t,Y_{t-h}]$, aber nicht **hinreichend**.
#
# D.h., es gibt schwache stationäre Prozess $(Y_t)_{t\in \mathbb{Z}}$ für die z.B.  $\bar{Y} \not\stackrel{a.s.}{\to} E[Y_t]$.

# %% [markdown] slideshow={"slide_type": "slide"}
# **Beispiel**: Zweipunktmischung mit konstanten Pfaden
#
# Sei 
# $$\mu =
# \begin{cases}
# -1, & \text{mit Wahrscheinlichkeit 0.5},\\[6pt]
#  1, & \text{mit Wahrscheinlichkeit 0.5}.
# \end{cases}
# $$  
#
# und $(Y_t)_{t\in \mathbb{Z}}$  definiert durch $Y_t = \mu$ für alle $t$.
#
#
# Das heißt:
#
# - Mit Wahrscheinlichkeit 0.5 ist die gesamte Realisation  
#   $ Y_t = 1 $ für alle $ t $.
# - Mit Wahrscheinlichkeit 0.5 ist die gesamte Realisation  
#   $ X_t = -1 $ für alle $ t $.
#   
# Dann gilt, dass $E[Y_t] = 0$ und $Cov[Y_t, Y_{t-h}] = 1$ für alle $t$ und $h$, aber für $T \to \infty$ gilt:
#
# $$\bar{Y} \stackrel{a.s.}{\to}
# \begin{cases}
# -1, & \text{mit Wahrscheinlichkeit 0.5},\\[6pt]
#  1, & \text{mit Wahrscheinlichkeit 0.5}.
# \end{cases}
# $$  

# %% [markdown] slideshow={"slide_type": "slide"}
# <blockquote style="width: auto; background-color: 
#                    lightyellow; color: black; 
#                    margin: 70px; 
#                    padding: 20px; 
#                    border: 3px solid #ccc;
#                    margin-bottom: 0px;
#                    margin-top: 10px
#                    ">
# Definition: (<strong>Kovarianz-Ergodizität</strong>)<br>
# Ein schwach stationärer Prozess $(Y_t)_{t\in \mathbb{Z}}$ ist kovarianz-ergodisch $:\!\!\iff$ Für $T \to \infty$ gilt:
# <br><br>
# 1. $\bar{Y} \stackrel{a.s.}{\to} \mu$ <br>
# 2. $\widehat{Cov}[Y_t, Y_{t-h}] \stackrel{a.s.}{\to}  \gamma(h) \in \mathbb{R}$
# <br><br>
# für alle $t, h \in \mathbb{Z}$.
# </blockquote>

# %% [markdown] slideshow={"slide_type": "fragment"}
# **Interpretation**:
# 1) Der Mittelwert der Zeitreihen konvergiert fast sicher gegen den Erwartungswert von $Y_t$.
# 2) $\hat{\rho}(h)$ ist ein stark konsistenter Schätzer für die Kovarianz zwischen den Zufallsvariablen $Y_t$ und $Y_{t-h}$. In diesem Sinne kann $\hat{\rho}(h)$ dann interpretiert werden.
#
# **Anmerkung**:
# Damit ein Prozess kovarianz-ergodisch sein kann, darf die ACF Funktion nicht zu langsam abfallen.

# %% [markdown] slideshow={"slide_type": "fragment"}
# **Zusammenhang zu STL**: 
# Eine STL-Zerlegung ist dann gut, wenn die Zeitreihe des Rests kovarianz-ergodisch bzw. schwach stationär ist (sofern nur die ersten beiden Momenten der Zeitreihen für die Schätzung einer Vorhersage benötigt werden).

# %% [markdown] slideshow={"slide_type": "slide"}
# # AR(1) Prozesse

# %% [markdown] slideshow={"slide_type": "slide"}
# **Die Klasse der (linearen) AR(1) Prozesse**
# <blockquote style="width: auto; background-color: 
#                    lightyellow; color: black; 
#                    margin: 70px; 
#                    padding: 20px; 
#                    border: 3px solid #ccc;
#                    margin-bottom: 0px;
#                    margin-top: 50px
#                    ">
# Definition: (<strong>Autoregressiver Prozess der Ordnung 1</strong>)<br>
# $(Y_t)_{t\in \mathbb{Z}}$ ist ein autoregressiver Prozess der Ordnung 1  $:\!\!\iff$<br> Für alle ${t\in \mathbb{Z}}$ gilt
#
# $
# \begin{align}
# Y_t &= c + aY_{t-1} + U_{t}
# \end{align}
# $
#
# wobei $(U_t)_{t\in \mathbb{Z}}$ Weißes Rauschen ist.
# </blockquote>
#
# - Wir bezeichnen diese Prozesse auch kurz als AR(1) Prozesse.
#
# - Die Zufallsvariable $Y_t$ ist also linear abhängig von der Zufallsvariable $Y_{t-1}$ davor und einem Zufallsfehler $U_t$.
# - Frage: Ist $(Y_t)_{t\in \mathbb{Z}}$ (schwach) stationär (und ergodisch)?

# %% [markdown] slideshow={"slide_type": "slide"}
# **Simulation von Realisierungen eines AR(1) Prozesses**
# - Um diese Frage zu untersuchen, ist es hilfreich Realisierungen des Prozesses zu generieren.
#
# - Wie können wir $T$ Realisierungen eines AR(1) Prozess $Y_t = c + a Y_{t-1} + U_t$ generieren?

# %% [markdown] slideshow={"slide_type": "fragment"}
# ```python
# import numpy as np
#
# T = 10
# (c, a) = (0, 0.5)
#
# u = np.random.normal(size=T)
# y = np.zeros(T)
# for t in range(1, T):
#     y[t] = c + a * y[t-1] + u[t] 
#     
# print(y)
# ```

# %% cell_style="center" hide_input=true slideshow={"slide_type": "fragment"}
import numpy as np

(c, a) = (0, 0.5)
T = 10
u = np.random.normal(size=T)
y  = np.zeros(T)

for t in range(T):
    y[t] = c + a * y[t-1] + u[t]
    
print(y)


# %% [markdown] slideshow={"slide_type": "slide"}
# Simulation von Realisierungen eines AR(1) Prozesses

# %% slideshow={"slide_type": "-"}
%matplotlib ipympl
from plv.plot import sim_ar
sim_ar(figsize=(16, 6))

# %% [markdown] slideshow={"slide_type": "slide"}
# Simulation von Realisierungen eines AR(1) Prozesses: Analyse der Stationarität

# %% slideshow={"slide_type": "-"}
%matplotlib ipympl
sim_ar(figsize=(16, 6), plot_mean_var=True)

# %% [markdown] slideshow={"slide_type": "slide"}
# **Skizze des Beweis für die schwache Stationarität des AR(1) Prozesses**
# <blockquote style="width: auto; background-color: 
#                    lightyellow; color: black; 
#                    margin: 70px; 
#                    padding: 5px; 
#                    border: 3px solid #ccc;
#                    margin-bottom: -0px;
#                    margin-top: 70px
#                    ">
# Theorem: (<strong>Hinreichende Bedingungen für die Stationarität eines AR(1) Prozesses</strong>)<br>
# Sei $Y_t = aY_{t-1} + U_t$, wobei $(U_t)_{t \in \mathbb{Z}}$ Weißes Rauschen ist und $\sup_{t \in \mathbb{Z}} E[Y_t^2] < \infty$. <br><br>
# Falls $|a| < 1$,  dann ist $(Y_t)_{t \in \mathbb{Z}}$ schwach stationär.
# </blockquote>
#
# - In diesem Fall ist der Prozess auch kovarianz-ergodisch.
# - Der Beweis dieses Theorems erfordert Kenntnisse der Maß- und Integrationstheorie.
#
# - Im Folgenden wird der Beweis nur skizziert.

# %% [markdown] slideshow={"slide_type": "slide"}
# **Beweisidee: Limes Repräsentation von $Y_t$ als eine Funktion von $(U_t)_{t \in \mathbb{Z}}$**
#
# - Rekursive Substituierung führt zu
#
#     $
#     \begin{align}
#     Y_t & = aY_{t-1} + U_t = a(aY_{t-2} + U_{t-1}) + U_t = \ldots = a^h Y_{t-h} + \sum_{i=0}^{h-1}a^{i}U_{t-i} =: X_h
#     \end{align}
#     $

# %% [markdown] slideshow={"slide_type": "fragment"}
# - Was passiert mit $X_h$, wenn $h\to\infty$? 
# <!-- &#9888;&#65039; $X_h$ ist eine Zufallsvariable. -->

# %% [markdown] slideshow={"slide_type": "fragment"}
# - Man kann zeigen, dass $\exists X \in L^2\colon X_h \stackrel{2}{\to} X:= \sum_{i=0}^{\infty}a^{i}U_{t-i}$ falls die Annahmen des Theorems erfüllt sind und folgern, dass 
#
#     $
#     \begin{align*}
#     E[Y_t] & = 0
#     \\
#     Cov[Y_t, Y_{t-h}] 
#     & = a^h\frac{\sigma_U^2}{1-a^2} \in \mathbb{R}
#     \end{align*}
#     $
#
# <!--
# $
# \begin{align*}
# E[Y_t] &= 0, \quad
# Cov[Y_t, Y_{t-h}] = a^h\frac{\sigma_U^2}{1-a^2} \in \mathbb{R}
# \end{align*}
# $
# -->
#
# <!--
# $
# \begin{align*}
# E[Y_t] & = 0
# \\
# Cov[Y_t, Y_{t-h}] 
# & = a^h\frac{\sigma_U^2}{1-a^2}
# \end{align*}
# $
# Somit ist $E[Y_t]=0$ und $\gamma(t, h) \in \mathbb{R}$ hängt nicht von $t$ ab. Folglich ist $(Y_t)_{t \in \mathbb{Z}}$ stationär. &#11035;
# -->

# %% [markdown] slideshow={"slide_type": "slide"}
# # Praktische Anwendung: Modellierung und Prognose der Inflationsrate

# %% [markdown] slideshow={"slide_type": "slide"}
# <div style="display: flex; align-items: center; margin-top: -20px;">
#   <div style="flex: 2; padding: 0px;">
#      <img src="./figures/inflation.png" alt="Inflationsrate" style="width: 4200px; height: 620px;"/>
#   </div>
#   <div style="flex: 30; padding: 100px; font-size: 25px;">
#     <ol style="margin: 0; padding: 0">
#       <li>Die <strong>Inflationsrate</strong> ist die prozentuale Veränderung der Verbraucherpreise zum Vorjahresmonat.</li>
#       <li>Aufgrund mehrerer Krisen ist die <strong>Inflationsrate</strong> seit 2 Jahren auf den höchsten Stand seit der Wiedervereinigung gestiegen (Stand: Ende 2022).</li>
#       <li>Wie können wir die Inflationsrate vorhersagen? </li>
#     </ol>
#   </div>
# </div>

# %% [markdown] slideshow={"slide_type": "slide"}
# <br>
#
# - Im Folgenden schätzen wir AR(1) Prozesse mittels des Kleinsten Quadrate Schätzers für mehrere "in-sample" Zeiträume.
#
# - Ein "in-sample" Zeitraum der Länge $T$ beinhaltet die Daten, die für die Schätzung benutzt werden,
#     und geht von Stichprobenanfang bis zu einem gewissen Monat. 
# - Die "out-of-sample" Daten sind dann die Daten nach diesem Monat.
# - Für diese "out-of-sample" Daten machen wir ab dem Zeitpunkt $T$ eine **Mehrschrittprognose** $\text{Pred}_T[Y_{T+h}], h\geq 1$, die rekursiv gegeben ist durch
#
# $$\text{Pred}_T[Y_{T+h}] = a\text{Pred}_T[Y_{T+h-1}]$$

# %% [markdown] slideshow={"slide_type": "slide"}
# **Modellierung der Inflationsrate mit einem AR(1) Prozess**

# %% slideshow={"slide_type": "-"}
%matplotlib ipympl
from plv.plot import forecast_inflation
forecast_inflation(figsize=(16, 5.4))

# %% [markdown] slideshow={"slide_type": "slide"}
# **Beobachtungen:**
# - Die Annahme der schwachen Stationarität ist ab der Corona Krise fraglich.
# - Auch wenn der geschätzte autoregressive Parameter $a$ des AR(1) Prozesses kleiner als 1 ist, wenn man bis zum aktuellsten Monat schätzt, so ist die langfristige Prognose eventuell zu hoch.
#
# **Frage:**
#
# Wie können wir unsere Modellierung verändern, falls die Ereignisse im Zeitraum Krise = [Januar 2020, Februar 2023] eine Ausnahme darstellen und diese die langfristige Prognose der Inflation nicht beeinflussen sollten?

# %% [markdown] slideshow={"slide_type": "fragment"}
# **Idee:**
#
# Definiere die Krisen Dummy $D_t$, so dass $D_t = 1$ wenn $t \in \text{Krise}$ und 0 sonst, und schätze
# $\begin{align}Y_t = c + aY_{t-1} + \delta D_t + U_t\end{align}$.

# %% [markdown] slideshow={"slide_type": "slide"}
# **Modellierung der Inflationsrate mit einem AR(1) Prozess mit Dummy**

# %% slideshow={"slide_type": "-"}
%matplotlib ipympl
forecast_inflation(dummy=True, figsize=(16, 5.4))

# %% [markdown] slideshow={"slide_type": "slide"}
# # Zusammenfassung
# <br>
#
# - Wir haben den Zusammenhang zwischen einem Zeitreihenprozess und -daten illustriert.
#
# - Wir haben die Definition der (schwachen) Stationarität kennen gelernt.
# - Wir haben den (linearen) AR(1) Prozess kennengelernt und untersucht wann er stationär ist.
# - Durch eine praktische Anwendung des AR(1) Prozess anhand der Modellierung der Inflationsrate haben wir das Konzept der Stationarität weiter vertieft und kritisch hinterfragt.
#


# %% [markdown] slideshow={"slide_type": "slide"}
# # Literatur
#
# Hamilton, James D. Time Series Analysis. Princeton University Press, 1994. https://doi.org/10.2307/j.ctv14jx6sm.
#
# Lütkepohl, Helmut. New Introduction to Multiple Time Series Analysis. Springer, 2005. https://doi.org/10.1007/978-3-540-27752-1
