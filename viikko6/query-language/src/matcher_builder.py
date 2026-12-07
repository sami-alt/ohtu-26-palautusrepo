from matchers import All, And, HasAtLeast, HasFewerThan, Not, Or, PlaysIn


class MatcherBuilder:
    def __init__(self, create_matcher=None):
        self._create_matcher = create_matcher

    def all(self):
        return self._append(All)

    def _append(self, create_matcher):
        if self._create_matcher is None:
            return MatcherBuilder(create_matcher)

        return MatcherBuilder(
            lambda: And(self.build(), create_matcher())
        )

    def and_(self, *matchers):
        return self._combine(And, matchers)

    def or_(self, *matchers):
        return self._combine(Or, matchers)

    def _combine(self, matcher_type, matchers):
        builders = matchers
        if self._create_matcher is not None:
            builders = (self, *matchers)

        return MatcherBuilder(
            lambda: matcher_type(*(builder.build() for builder in builders))
        )
    def one_of(self, *matchers):
        return self._combine(Or, matchers)

    def not_(self, matcher):
        return self._append(lambda: Not(matcher.build()))

    def plays_in(self, team):
        return self._append(lambda: PlaysIn(team))

    def has_at_least(self, value, attr):
        return self._append(lambda: HasAtLeast(value, attr))

    def has_fewer_than(self, value, attr):
        return self._append(lambda: HasFewerThan(value, attr))

    def build(self):
        if self._create_matcher is None:
            return All()

        return self._create_matcher()

    def matcher(self):
        return self.build()
