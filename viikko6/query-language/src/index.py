from statistics import Statistics
from player_reader import PlayerReader
from matchers import All, And, HasAtLeast, Not, PlaysIn
from matcher_builder import MatcherBuilder

def main():
    url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
    reader = PlayerReader(url)
    stats = Statistics(reader)

    matcher = And(
        Not(HasAtLeast(2, "goals")),
        PlaysIn("NYR")
    )

    filtered_with_matcher = stats.matches(matcher)
    print(len(filtered_with_matcher))

    build = MatcherBuilder()
    '''
    matcher2 = build.and_(
        build.has_at_least(70, "points"),
        build.or_(
            build.plays_in("COL"),
            build.plays_in("FLA"),
            build.plays_in("BOS")
        )
    ).matcher()
    filtered_with_all = stats.matches(All())
    print(len(filtered_with_all))

    '''
    matcher = (
        build
    .one_of(
      build.plays_in("PHI")
          .has_at_least(10, "assists")
          .has_fewer_than(10, "goals"),
      build.plays_in("EDM")
          .has_at_least(50, "points")
    )
    .build()
)

    for player in stats.matches(matcher):
        print(player)


if __name__ == "__main__":
    main()
