# Human Behaviors and Privacy Labs

Hands-on privacy labs you run on your own computer: Windows, Mac or Linux. Each folder is one lab with everything
it needs and a step-by-step guide (its `README.md`) written for beginners.

| Folder | What you do |
|---|---|
| [`tracker_lab/`](tracker_lab/README.md) | Visit two practice websites and watch, live, what a tracker on both of them learns about you: cookies, a tracking pixel, a click ID and a browser fingerprint. Then turn blocking on and see what still gets through |
| [`data_flow_lab/`](data_flow_lab/README.md) | Read a made-up parking app's privacy policy, write down and draw every flow of data, check the words against the app's settings, and decide which flows fit and which don't. Then do the same for a real app you use |
| [`tracker_measurement_lab/`](tracker_measurement_lab/README.md) | Use a browser's own developer tools to measure a website: who it contacts, which cookies it leaves, and if a script is fingerprinting you. First on two practice sites, then on real sites you pick |
| [`linkage_lab/`](linkage_lab/README.md) | Put names back on an "anonymous" table by joining it with a public list. Then take detail out until it passes k-anonymity, measure what that cost, and attack it again |
| [`differential_privacy_lab/`](differential_privacy_lab/README.md) | Ask 2,000 made-up riders an awkward question without giving anyone away: first with coin flips, then with Laplace noise. Choose epsilon, plot how far off your answers get, and break it in three ways. Then do it for a library's data |
| [`network_observer_lab/`](network_observer_lab/README.md) | Watch your own visits in Wireshark the way somebody on your network could: over plain HTTP, over HTTPS and with encrypted DNS, on a made-up library's website. Then do it with one real site and with Tor, and write down what could be read, and what your result doesn't prove |
| [`membership_inference_lab/`](membership_inference_lab/README.md) | Ask a made-up sleep clinic's model about a patient and work out if that patient was in its training data. Measure how good the attack is, train the model again with differential privacy, and attack it again. Then do it for a debt helpline's data |

**Start here:** open the lab's guide from the table and follow it from the top.

**Can't install Docker on your computer?** Make a free Linux virtual machine with [`VM_SETUP.md`](VM_SETUP.md) and do the labs
in there. You set it up once, for all the labs.

Use these labs only on your own computer. All the sites, names and data in them are made up.

## License

You're welcome to use these labs to learn, teach and experiment. You just can't make money from them.

- **Code** (scripts, Python, Dockerfiles, compose files, the practice web pages): [PolyForm Noncommercial 1.0.0](LICENSE).
- **Guides** (the `README.md` files): [CC BY-NC-SA 4.0](LICENSE-docs). Credit "Marbendill" and link to the
  [YouTube channel](https://www.youtube.com/@MarbendillLLC). If you share a changed version, use the same license.

**Instructors** may use these labs in classes, paid or not. Just don't sell the labs themselves or repackage them
into a paid product.

Third-party software the labs download (Debian, Ubuntu, Chromium, Playwright, noVNC and others) keeps its own license.
