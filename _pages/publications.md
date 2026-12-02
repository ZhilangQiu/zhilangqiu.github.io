---
layout: archive
title: "Publications"
permalink: /publications/
author_profile: false
---

{% include base_path %}

<p class="page__lead">
  {{ site.publications.size }} peer-reviewed journal articles and {{ site.data.abstracts.size }} conference papers and abstracts. <span class="pub__me">Qiu Z</span> highlighted; <sup>#</sup> denotes equal contribution.
  Also on <a href="{{ site.author.googlescholar }}">Google Scholar</a>.
</p>

<p class="jump-links"><a href="#journal-articles">Journal Articles</a> &middot; <a href="#conference-papers-and-abstracts">Conference Papers &amp; Abstracts</a></p>

<h2 id="journal-articles">Journal Articles</h2>

{% assign pubs = site.publications | sort: "date" | reverse %}
{% assign groups = pubs | group_by_exp: "p", "p.date | date: '%Y'" %}
{% for g in groups %}
<section class="pub-year">
  <h3 class="pub-year__label">{{ g.name }}</h3>
  <ul class="rail-list pub-list">
    {% for post in g.items %}{% include pub-entry.html hide_year=true %}{% endfor %}
  </ul>
</section>
{% endfor %}

<h2 id="conference-papers-and-abstracts">Conference Papers &amp; Abstracts</h2>

{% include abstracts-list.html group=true %}
