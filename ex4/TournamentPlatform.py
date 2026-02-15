from ex4.TournamentCard import TournamentCard


class TournamentPlatform:
    def __init__(self) -> None:
        self.registered_cards = []
        self.total_cards = 0
        self.matches_played = 0
        self.id_counter = dict()
        self.total_rating = 0

    def register_card(self, card: TournamentCard) -> str:
        card_id = card.get_card_info().get("id")
        if card_id is None:
            card_name = card.get_card_info().get("name")
            card_name = card_name.lower().replace(" ", "_")
            try:
                self.id_counter[card_name] += 1
                id_count = "{:03}".format(self.id_counter[card_name])
            except KeyError:
                self.id_counter[card_name] = 1
                id_count = "001"
            card_id = card_name + "_" + id_count
            card.get_card_info()["id"] = card_id
        self.registered_cards.append(card)
        self.total_cards += 1
        self.total_rating += card.get_card_info().get("rating")
        return card_id

    def create_match(self, card1_id: str, card2_id: str) -> dict:
        try:
            card1 = next(
                c for c in self.registered_cards
                if c.get_card_info().get("id") == card1_id
            )
            card2 = next(
                c for c in self.registered_cards
                if c.get_card_info().get("id") == card2_id
            )
        except StopIteration:
            return dict()
        self.matches_played += 1
        c1_attack = card1.get_card_info().get("attack")
        c2_attack = card2.get_card_info().get("attack")
        winner = card1 if c1_attack > c2_attack else card2
        loser = card1 if c1_attack < c2_attack else card2
        winner.get_card_info()["rating"] += 16
        winner.get_card_info()["wins"] += 1
        winner_rating = winner.get_card_info()["rating"]
        loser.get_card_info()["rating"] -= 16
        loser.get_card_info()["losses"] += 1
        loser_rating = loser.get_card_info()["rating"]
        match_result = {
            "winner": winner.get_card_info().get("id"),
            "loser": loser.get_card_info().get("id"),
            "winner_rating": winner_rating,
            "loser_rating": loser_rating
        }
        return match_result

    def get_leaderboard(self) -> list:
        data_list = list()
        leaderboard = list()
        for c in self.registered_cards:
            card_data = c.get_card_info()
            name = card_data.get("name")
            rating = card_data.get("rating")
            wins = card_data.get("wins")
            losses = card_data.get("losses")
            data_list.append((name, rating, wins, losses))
        data_list.sort(key=lambda d: d[1], reverse=True)
        for card_data in data_list:
            name, rating, wins, losses = card_data
            leaderboard.append(f"{name} - Rating: {rating} ({wins}-{losses})")
        return leaderboard

    def generate_tournament_report(self) -> dict:
        try:
            avg_rating = self.total_rating / self.total_cards
        except ZeroDivisionError:
            avg_rating = 0
        report = {
            "total_cards": self.total_cards,
            "matches_played": self.matches_played,
            "avg_rating": int(avg_rating),
            "platform_status": "active"
        }
        return report
