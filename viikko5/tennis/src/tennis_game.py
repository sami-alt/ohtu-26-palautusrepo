class TennisGame:
    _LOVE = 0
    _FIFTEEN = 1
    _THIRTY = 2
    _FORTY = 3
    _POINTS_REQUIRED_TO_WIN = _FORTY + 1
    _ADVANTAGE_MARGIN = 1
    _WINNING_MARGIN = 2

    _POINT_NAMES = {
        _LOVE: "Love",
        _FIFTEEN: "Fifteen",
        _THIRTY: "Thirty",
        _FORTY: "Forty",
    }
    _TIED_SCORE_NAMES = {
        _LOVE: "Love-All",
        _FIFTEEN: "Fifteen-All",
        _THIRTY: "Thirty-All",
    }

    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = self._LOVE
        self.player2_score = self._LOVE

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_score = self.player1_score + 1
        else:
            self.player2_score = self.player2_score + 1

    def get_score(self):
        if self.player1_score == self.player2_score:
            return self._get_tied_score()
        if (
            self.player1_score >= self._POINTS_REQUIRED_TO_WIN
            or self.player2_score >= self._POINTS_REQUIRED_TO_WIN
        ):
            return self._get_score_with_a_leader()
        return self._get_score_before_advantage()

    def _get_tied_score(self):
        return self._TIED_SCORE_NAMES.get(self.player1_score, "Deuce")

    def _get_score_with_a_leader(self):
        score_difference = self.player1_score - self.player2_score

        if score_difference == self._ADVANTAGE_MARGIN:
            return "Advantage player1"
        if score_difference == -self._ADVANTAGE_MARGIN:
            return "Advantage player2"
        if score_difference >= self._WINNING_MARGIN:
            return "Win for player1"
        return "Win for player2"

    def _get_score_before_advantage(self):
        player1_score = self._get_point_name(self.player1_score)
        player2_score = self._get_point_name(self.player2_score)
        return f"{player1_score}-{player2_score}"

    def _get_point_name(self, score):
        return self._POINT_NAMES.get(score, "Forty")
