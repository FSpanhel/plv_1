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

# %% [markdown] toc=true
# <h1>Table of Contents<span class="tocSkip"></span></h1>
# <div class="toc"><ul class="toc-item"><li><span><a href="#About" data-toc-modified-id="About-1"><span class="toc-item-num">1&nbsp;&nbsp;</span>About</a></span></li><li><span><a href="#Offene-Punkte:" data-toc-modified-id="Offene-Punkte:-2"><span class="toc-item-num">2&nbsp;&nbsp;</span>Offene Punkte:</a></span></li><li><span><a href="#Notation" data-toc-modified-id="Notation-3"><span class="toc-item-num">3&nbsp;&nbsp;</span>Notation</a></span></li><li><span><a href="#Strikte-Stationarität" data-toc-modified-id="Strikte-Stationarität-4"><span class="toc-item-num">4&nbsp;&nbsp;</span>Strikte Stationarität</a></span><ul class="toc-item"><li><span><a href="#Strikte-(oder-starke)-Stationarität" data-toc-modified-id="Strikte-(oder-starke)-Stationarität-4.1"><span class="toc-item-num">4.1&nbsp;&nbsp;</span>Strikte (oder starke) Stationarität</a></span></li><li><span><a href="#⭐-Formale-Definition-(strikte-Stationarität)" data-toc-modified-id="⭐-Formale-Definition-(strikte-Stationarität)-4.2"><span class="toc-item-num">4.2&nbsp;&nbsp;</span>⭐ Formale Definition (strikte Stationarität)</a></span></li><li><span><a href="#🔍-Anschaulich" data-toc-modified-id="🔍-Anschaulich-4.3"><span class="toc-item-num">4.3&nbsp;&nbsp;</span>🔍 Anschaulich</a></span></li></ul></li><li><span><a href="#Ergodizität" data-toc-modified-id="Ergodizität-5"><span class="toc-item-num">5&nbsp;&nbsp;</span>Ergodizität</a></span></li><li><span><a href="#Schwach-Stationär-oder-nicht?" data-toc-modified-id="Schwach-Stationär-oder-nicht?-6"><span class="toc-item-num">6&nbsp;&nbsp;</span><strong>Schwach Stationär oder nicht?</strong></a></span><ul class="toc-item"><li><span><a href="#Testen-von-schwacher-Stationarität" data-toc-modified-id="Testen-von-schwacher-Stationarität-6.1"><span class="toc-item-num">6.1&nbsp;&nbsp;</span><strong>Testen von schwacher Stationarität</strong></a></span></li></ul></li><li><span><a href="#Ein-kurzer-Ausblick-zur-statistischen-Inferenz-für-Zeitreihendaten" data-toc-modified-id="Ein-kurzer-Ausblick-zur-statistischen-Inferenz-für-Zeitreihendaten-7"><span class="toc-item-num">7&nbsp;&nbsp;</span>Ein kurzer Ausblick zur statistischen Inferenz für Zeitreihendaten</a></span></li></ul></div>

# %% [markdown]
# # About
# This notebooks contains unfinshed notes that should be integrated into zeitreihen.ipynb

# %% [markdown]
# # Offene Punkte:
# - Ggf. Unterlagen vom EVD Kapitel Zeitreihen hier eintragen
# - Stationarität
#     - Interpretation von Lag Plots nur sinnvoll für stationären Prozess, sowohl ACF mit Lag j als Schätzer für die Korrelation zwischen t und t-j
#     - Evtl. Beispiel FGM positiv/negativ je nach t gerade/ungerade so dass Lag Plot unabhängigkeit anzeigt
#     - Zusammenhang Trajektorie und Lag Plot zeigen (Sim AR(1) mit Unterschiedlichen a Parameter, wie sehen die Traktorien zwischen (t, t-1) aus und der entsprechende Lagplot

# %% [markdown]
# # Notation
#
# - Variable to be forecast: a random variable $Y_t$.
# - ${\cal I}_t$ is the *information* that is available up to period $t$. For instance,
#   ${\cal I}_t = \{Y_1,Y_2,\dots,Y_{t}\}$ contains the information of the time series $Y$ up to period $t$
# - $Y_{t+h} |{\cal I}_t$ is the random variable $Y_{t+h}$ given what we know about ${\cal I}_t$.
# - A *point forecast* is a functional of the distribution of $Y_{t+h} |{\cal I}_t$. If not stated otherwise, we use the expectation of $Y_{t+h}|{\cal I}_t$, i.e., $\text{E}[Y_{t+h} |{\cal I}_t]$ and denote this forecast by **$\hat{Y}_{T+h|T}$**.
# - The *forecast variance* is $\text{Var}[Y_{t+h} |{\cal I}_t]$.
# - A *prediction interval* $(l, u)$ or *interval forecast* of $Y_{t+h} |{\cal I}_t$ with level $\alpha$ satisfies $\text{P}(l \leq Y_{t+h} \leq u| {\cal I}_t)\leq \alpha$.

# %% [markdown] slideshow={"slide_type": "skip"}
# # Strikte Stationarität
# - noch sehr unfinished, brauche ich für Definition Ergodizität und evtl. auch für asymptotische Verteilung Erwartungswert Schätzer

# %% [markdown] slideshow={"slide_type": "skip"}
# ## Strikte (oder starke) Stationarität
#
# Strikte/starke Stationarität eines zeitdiskreten Prozesses bedeutet,  
# dass **alle gemeinsamen Verteilungen invariant gegenüber Zeitverschiebungen** sind.
#
# ---
#
# ## ⭐ Formale Definition (strikte Stationarität)
#
# Ein Prozess \((X_t)_{t \in \mathbb{Z}}\) heißt **streng/stark/strikt stationär**, wenn für alle
#
# - Zeitpunkte \(t_1, \dots, t_n\),
# - alle Verschiebungen \(h \in \mathbb{Z}\),
# - und alle \(n \in \mathbb{N}\)
#
# gilt:
#
# \[
# (X_{t_1}, X_{t_2}, \dots, X_{t_n})
# \;\overset{d}{=}\;
# (X_{t_1 + h}, X_{t_2 + h}, \dots, X_{t_n + h}).
# \]
#
# Das heißt:  
# **Die vollständige gemeinsame Verteilung des Prozesses ist invariant unter jeder Zeitverschiebung.**
#
# ---
#
# ## 🔍 Anschaulich
#
# Ein strikt stationärer Prozess „sieht statistisch immer gleich aus“, egal:
#
# - wann man ihn beobachtet,  
# - wie viele Werte man gemeinsam betrachtet,  
# - wie weit man ihn in der Zeit verschiebt.
#
# Nicht nur Mittelwert oder Varianz bleiben gleich,  
# sondern **jede Verteilung jeder beliebigen Blocklänge**.
#

# %% [markdown]
# # Ergodizität

# %% [markdown] slideshow={"slide_type": "skip"}
# <blockquote style="width: auto; background-color: 
#                    lightyellow; color: black; 
#                    margin: 70px; 
#                    padding: 20px; 
#                    border: 3px solid #ccc;
#                    margin-bottom: 0px;
#                    margin-top: 50px
#                    ">
# Definition: (<strong>Ergodizität</strong>)<br>
# Sei $(Y_t)_{t\in \mathbb{Z}}$ ein stationärer Prozess. 
#     
# $(Y_t)_{t\in \mathbb{Z}}$ ist ergodisch $:\!\!\iff$<br>
#
# $
# \frac{1}{T}\sum_{t=1}^{T} f(Y_t)
# \;\xrightarrow[T\to\infty]{\text{fast sicher}}\;
# \mathbb{E}[f(Y_0)]
# \quad\text{für alle $L_1$ integrierbaren  Funktionen} f.
# $
# </blockquote>
#
#
# **CHECK** Warum konvergieren dann Autokovarianzschätzer auch?
#
# Nachschauen fast sicher

# %% [markdown] slideshow={"slide_type": "slide"}
# # **Schwach Stationär oder nicht?**
# - Folgende Plots sollen zeigen, das es manchmal einfach ist, das nicht-vorhanden sein von schwache stationarität optisch zu sehen, manchmal aber auch nicht
# - Hier auch mal CMP(1) Prozesse mit Clayton oder so generieren, die zeigen, dass man halt oft nicht unterscheiden aufgrund einer Trajektorie
# - Hier evtl. auch mehrere Simulationen der Klausuraufgabe 5a) um zu zeigen, dass zwei komplett verschiedene DGPs die selben Daten generieren können
#
# <img src="./figures/stationary_or_not.png" alt="Agile" width="1700"/>
#
# [Source](https://github.com/robjhyndman/fpp3_slides/blob/main/9-1-stationarity.pdf)

# %% [markdown] slideshow={"slide_type": "skip"}
# ## **Testen von schwacher Stationarität**
#
# - Es gibt Tests (Augmented-Dickey-Fuller) um (schwache) Stationarität zu testen.
# - Allerdings machen dieses Test sehr starke Annahmen (Augmented-Dickey-Fuller geht von einem AR Prozess aus und normalverteilten Innovatione unter $H_0$)
#   und haben oft nur Power wenn es grafisch schon offensichtlich ist
# - Ohne strikte Annahmen über die Klasse der zugrundeliegenden Modelle (z.B. Begrenzung der Modellkomplexität) sind Stationarität und Nicht-Stationarität beobachtungsäquivalent.
# - Anders ausgedrückt: Stationäre oder nicht-stationäre Modelle können ähnliche Zeitreihen generieren
# - es gibt immer stationäre Prozesse, die so nahe an der Nicht-Stationarität liegen (
# - Stationarität vs. Nicht-Stationarität können wir nicht alleine aus den Daten entscheiden. Es sind zusätzliche Informationen oder Annahmen nötig.

# %% [markdown] slideshow={"slide_type": "slide"}
# **Testen von schwacher Stationarität**
# - Es gibt Tests (Augmented-Dickey-Fuller) um (schwache) Stationarität zu testen.
# - Problem der Beobachtungsäquivalenz: In endlichen Stichproben können nicht-stationäre Prozesse und nicht-stationäre Prozesse nicht unterscheidbar sein
# - Die Eigenschaft "Stationarität" lässt sich nicht rein datengestützt verifizieren.
# - Eine Entscheidung erfordert zwingend externe Zusatzannahmen über den datengenerierenden Prozess.

# %% [markdown] slideshow={"slide_type": "slide"}
# # Ein kurzer Ausblick zur statistischen Inferenz für Zeitreihendaten

# %% [markdown] slideshow={"slide_type": "slide"}
# Wenn die Daten $(Y_t)_{t\in\mathbb{Z}}$ durch einen White Noise Prozess generiert werden, d.h., 
#
# 1. $E[Y_t] = \mu \in \mathbb{R}$ <br>
# 2. $Var[Y_t] = \sigma^2 = \gamma(0) > 0$ <br>
# 3. $Cov[Y_t, Y_{t-h}] = 0$ für alle $h \neq 0$
#
# für alle $t \in \mathbb{Z}$, dann gilt für den Stichprobenmittelwert $\bar{Y}_T = \frac{1}{T}\sum_{t=1}^n Y_t$  für $T \to \infty$:
#
# $
# \sqrt{n}(\bar{Y}_T - \mu) \xrightarrow{d} \mathcal{N}(0, \sigma^2).
# $
#
# D.h., $\bar{Y}_T$ ist asymptotisch normalverteilt mit einer Varianz, die der Varianz von $Y_t$ entspricht.
#

# %% [markdown] slideshow={"slide_type": "fragment"}
# **Was ist die asymptotische Verteilung von $\bar{Y}_T$ wenn $(Y_t)_{t\in\mathbb{Z}}$ kovarianz-ergodisch ist, aber kein White Noise Prozess?**

# %% [markdown] slideshow={"slide_type": "slide"}
# [TODO: Simulation Verteilung von $\bar{Y}_T$ für AR(1) Prozess mit $a$ positiv und negativ]

# %% [markdown] slideshow={"slide_type": "slide"}
# <blockquote style="width: auto; background-color: 
#                    lightyellow; color: black; 
#                    margin: 70px; 
#                    padding: 5px; 
#                    border: 3px solid #ccc;
#                    margin-bottom: -0px;
#                    margin-top: 70px
#                    ">
# Theorem: (<strong>Asymptotische Verteilung des Mittelwert Schätzers für eine Zeitreihe</strong>)<br>
#     Sei $(Y_t)_{t\in\mathbb{Z}}$ ein <strong>strikt</strong> stationärer Prozess mit gewissen Regularitätsannahmen (z.B. Strong Mixing mit ausreichend schnell abnehmenden Mixing Koeffizienten). Dann gilt für den Stichprobenmittelwert $\bar{Y}_T = \frac{1}{T}\sum_{t=1}^n Y_t$  für $T \to \infty$:
# $$
# \sqrt{n}(\bar{Y}_T - \mu) \xrightarrow{d} \mathcal{N}(0, V_{LR}), 
# $$
# wobei
# $$
# V_{LR} = \sum_{h=-\infty}^{\infty} \gamma(h) = \gamma(0) + 2 \sum_{h=1}^{\infty} \gamma(h)
# $$ die Long-Run Variance die Summer aller Autokovarianzen $\gamma(h) := \text{Cov}[Y_t, Y_{t-h}]$ ist.
# </blockquote>
#
# Anmerkungen:
# - Strong Mixing mit polynomialer Rate kann man sich so vorstellen, dass die Zufallsvariable $Y_t$ und $Y_{t-h}$ schnell genug "unabhängig" werden wenn $h\to\infty$.
# - Strikte Stationarität werden wir später noch behandeln.
#

# %% [markdown] slideshow={"slide_type": "fragment"}
# - Während bei unabhängigen Daten (i.i.d.) einfach die Varianz $\sigma_{Y_t}^2$ (also $\gamma(0)$) steht, müssen wir bei zeitlicher Abhängigkeit hier **alle zeitlichen Abhängigkeiten** berücksichtigen.
#     * Da $\sum_{h=1}^{\infty} \gamma(h) \in \mathbb{R}$ folgt, dass eine notwendige Bedingung für die asymptotische Normalverteilung von $\bar{Y}_T$ die absolute Summierbarkeit aller Kovarianzen ist.
#     * Wenn die Daten **positiv autokorreliert** sind (typisch in der Ökonomie, $\gamma(h) > 0$), ist $V_{LR} > \gamma(0)$. Das bedeutet: Der Mittelwert streut viel stärker, als man es bei unabhängigen Daten erwarten würde. Ein Standard-Konfidenzintervall wäre also viel zu eng (und damit falsch).
#     * Wenn die Daten **negativ autokorreliert** sind (Mean Reversion), ist $V_{LR} < \gamma(0)$. Der Mittelwert ist präziser.
