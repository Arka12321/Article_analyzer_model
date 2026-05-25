"""
Sample news articles for testing the NewsAnalyzer pipeline.
Covers: Politics, Technology, Business, Health, Environment
"""

ARTICLES = [
    {
        "id": 1,
        "title": "OpenAI Launches GPT-5 with Unprecedented Reasoning Capabilities",
        "source": "TechCrunch",
        "date": "2025-03-15",
        "text": """
        OpenAI has officially launched GPT-5, its most advanced artificial intelligence
        model to date, boasting unprecedented reasoning and problem-solving capabilities.
        The new model, unveiled by CEO Sam Altman at a San Francisco press conference,
        demonstrates significant improvements in mathematical reasoning, code generation,
        and multi-step logical thinking compared to its predecessors.

        Microsoft, which has invested over $13 billion in OpenAI, announced it will
        integrate GPT-5 into its Azure cloud platform and Microsoft 365 productivity suite
        starting next quarter. Google and Anthropic are expected to respond with their own
        next-generation models in the coming months.

        Researchers at MIT and Stanford have praised the model's ability to handle
        complex scientific problems, while critics including Elon Musk raised concerns
        about AI safety and the rapid pace of development. The European Union's AI Act
        regulators confirmed they are reviewing the new model's deployment guidelines.

        GPT-5 is available via API starting today, with enterprise pricing announced
        at $0.015 per thousand tokens. OpenAI reported that early benchmarks show
        GPT-5 outperforms human experts on over 87% of standardized professional exams.
        """
    },
    {
        "id": 2,
        "title": "Federal Reserve Raises Interest Rates Amid Persistent Inflation Fears",
        "source": "Reuters",
        "date": "2025-03-18",
        "text": """
        The Federal Reserve raised its benchmark interest rate by 25 basis points on
        Wednesday, pushing the federal funds rate to a 22-year high of 5.75%, as
        policymakers continue their battle against stubborn inflation that has remained
        above the Fed's 2% target for over three years.

        Fed Chair Jerome Powell emphasized in a press conference that the central bank
        remains committed to restoring price stability, even at the cost of slower
        economic growth. Wall Street reacted negatively, with the S&P 500 falling
        1.8% and the Dow Jones Industrial Average dropping over 600 points following
        the announcement.

        Treasury Secretary Janet Yellen acknowledged the difficult economic environment
        but expressed confidence that the U.S. economy can achieve a soft landing.
        Goldman Sachs and JPMorgan Chase both revised their GDP growth forecasts
        downward, with Goldman now projecting just 1.2% growth for the full year.

        Small business owners across America reported increasing difficulty accessing
        credit, with the National Federation of Independent Business survey showing
        confidence at its lowest level since the 2008 financial crisis. Congress is
        expected to hold hearings on the Fed's aggressive monetary policy next month.
        """
    },
    {
        "id": 3,
        "title": "WHO Declares New Respiratory Virus a Global Health Emergency",
        "source": "BBC Health",
        "date": "2025-03-20",
        "text": """
        The World Health Organization declared a Public Health Emergency of International
        Concern on Thursday after a novel respiratory virus, provisionally named RSV-X,
        spread to 34 countries across six continents within three weeks of its initial
        detection in Jakarta, Indonesia.

        WHO Director-General Dr. Tedros Adhanom Ghebreyesus urged calm while calling
        for immediate international cooperation. The virus has infected approximately
        180,000 people globally, with a case fatality rate of 2.3%, primarily affecting
        elderly patients and those with pre-existing cardiovascular conditions.

        Pfizer and Moderna both announced emergency research programs to develop vaccines
        using the mRNA technology platforms proven successful during the COVID-19 pandemic.
        Scientists at Oxford University's Jenner Institute said initial genomic sequencing
        suggests the virus has limited mutation potential, which could be favorable for
        vaccine development.

        Governments in Europe, Asia, and North America began implementing precautionary
        travel restrictions and reinstating mask mandates in hospitals and public transport.
        The U.S. Centers for Disease Control confirmed 2,400 cases domestically, with
        clusters identified in New York, Los Angeles, and Chicago.
        """
    },
    {
        "id": 4,
        "title": "Amazon Rainforest Suffers Record Deforestation in 2024",
        "source": "The Guardian",
        "date": "2025-03-10",
        "text": """
        Brazil's National Institute for Space Research reported that the Amazon rainforest
        lost a record 13,235 square kilometers of forest cover in 2024, surpassing the
        previous record set in 2019 and raising alarm among climate scientists and
        environmental activists worldwide.

        President Luiz Inácio Lula da Silva, who had promised to achieve zero deforestation
        by 2030, faced intense criticism from environmental groups including Greenpeace
        and WWF. The data showed that illegal mining operations and cattle ranching
        expansion were the primary drivers of forest loss in the Para and Amazonas states.

        Scientists at Brazil's INPE institute warned that the Amazon is approaching a
        tipping point beyond which it could transform irreversibly into a dry savanna,
        releasing billions of tons of stored carbon dioxide into the atmosphere and
        accelerating global climate change. The Amazon currently stores an estimated
        150 billion tons of carbon.

        The United Nations Environment Programme called for emergency international
        funding to support Brazil's enforcement agencies. Germany and Norway, which
        together contribute over $1 billion annually to the Amazon Fund, threatened
        to suspend payments unless deforestation rates improve significantly by 2026.
        """
    },
    {
        "id": 5,
        "title": "India Wins Cricket World Cup in Historic Final Against Australia",
        "source": "ESPN",
        "date": "2025-03-22",
        "text": """
        India claimed their third Cricket World Cup title in a breathtaking final against
        Australia at the newly constructed Narendra Modi Stadium in Ahmedabad, winning
        by 47 runs in front of a record crowd of 135,000 spectators. Captain Rohit Sharma
        led from the front with a magnificent 121-run innings, while spinner Ravindra
        Jadeja took five wickets to seal the historic victory.

        The match, watched by an estimated 650 million viewers globally, was described
        by former Australian captain Ricky Ponting as the greatest World Cup final in
        cricket history. Virat Kohli, who retired from international cricket last year,
        was seen celebrating in the stands alongside BCCI President Jay Shah.

        Prime Minister Narendra Modi personally congratulated the team and announced
        a national holiday to celebrate the victory. The Board of Control for Cricket
        in India confirmed that each player would receive a prize of 5 crore rupees.

        Australia's coach Andrew McDonald acknowledged India's superiority throughout
        the tournament and praised the performance of young opener Shubman Gill, who
        finished as the tournament's leading run-scorer with 876 runs across nine matches.
        """
    },
    {
        "id": 6,
        "title": "US Senate Passes Landmark Bipartisan Climate Bill",
        "source": "Washington Post",
        "date": "2025-03-19",
        "text": """
        The United States Senate passed the Clean Future Act by a bipartisan vote of
        62-38 on Tuesday, representing the most ambitious climate legislation in American
        history with $500 billion in spending commitments over ten years to transition
        the country to clean energy and reduce carbon emissions by 65% by 2035.

        President Biden signed the bill into law hours after its passage, calling it
        a defining moment for American climate leadership. The legislation includes
        major tax incentives for electric vehicles, offshore wind development, and
        carbon capture technology, as well as penalties for companies that fail to
        meet new emissions standards.

        Democratic Senator Chuck Schumer and Republican Senator Lisa Murkowski, who
        co-sponsored the bill, praised the spirit of cooperation that made the
        legislation possible. Environmental organizations including the Sierra Club
        and Natural Resources Defense Council celebrated the vote as a historic victory.

        The American Petroleum Institute expressed disappointment with the bill's
        fossil fuel provisions but pledged to work constructively with the administration.
        Economists at the Brookings Institution projected the legislation could create
        up to 2.5 million clean energy jobs over the next decade.
        """
    },
]
