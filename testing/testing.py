@app.route('/Airport_random/<int:n>')
def Airport_random(n):
    haku = random_airport(n)
    return haku

@app.route('/Stats/<n>')
def Staats(n):
    haku = stats(n)
    return haku

@app.route('/Get_score/<n>')
def Get_scoree(n):
    haku = get_score(n)
    return haku