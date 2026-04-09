from typing import TypedDict


class Book(TypedDict):
    title: str
    author: str
    themes: list[str]
    short_summary: str
    full_summary: str


BOOKS: list[Book] = [
    {
        "title": "1984",
        "author": "George Orwell",
        "themes": ["distopie", "supraveghere", "libertate", "adevăr", "manipulare"],
        "short_summary": (
            "Winston Smith trăiește într-o societate totalitară în care statul controlează "
            "informația, limbajul și chiar gândirea oamenilor. "
            "Sub privirea permanentă a lui Big Brother, el începe să se îndoiască de sistem "
            "și caută adevărul. "
            "Cartea explorează frica, propaganda și lupta pentru libertate interioară."
        ),
        "full_summary": (
            "Romanul lui George Orwell descrie o societate distopică aflată sub controlul total al statului. "
            "Oamenii sunt supravegheați constant de Big Brother, iar gândirea liberă este considerată crimă. "
            "Winston Smith, personajul principal, încearcă să reziste acestui regim opresiv și să păstreze un sens al adevărului. "
            "Este o poveste despre libertate, manipulare ideologică și distrugerea individualității."
        ),
    },
    {
        "title": "The Hobbit",
        "author": "J.R.R. Tolkien",
        "themes": ["aventură", "prietenie", "magie", "curaj", "fantasy"],
        "short_summary": (
            "Bilbo Baggins, un hobbit liniștit, este atras într-o aventură neașteptată alături de un grup de pitici și vrăjitorul Gandalf. "
            "Călătoria îi testează curajul și istețimea. "
            "Povestea este plină de creaturi fantastice, prietenii neașteptate și momente de transformare personală."
        ),
        "full_summary": (
            "Bilbo Baggins, un hobbit confortabil și fără gust pentru aventură, este invitat într-o misiune de a recupera comoara piticilor păzită de dragonul Smaug. "
            "Pe parcursul călătoriei, el descoperă curajul și resursele interioare pe care nu știa că le are. "
            "Povestea este plină de creaturi fantastice, pericole, prietenii și alegeri morale. "
            "Este o carte despre maturizare, loialitate și spirit de aventură."
        ),
    },
    {
        "title": "Harry Potter and the Sorcerer's Stone",
        "author": "J.K. Rowling",
        "themes": ["magie", "prietenie", "aventură", "școală", "identitate"],
        "short_summary": (
            "Harry descoperă că este vrăjitor și ajunge la Hogwarts, unde își găsește prieteni și un nou sens al apartenenței. "
            "Împreună cu Ron și Hermione, începe să descopere secretele lumii magice. "
            "Cartea vorbește despre curaj, prietenie și începutul unei lupte dintre bine și rău."
        ),
        "full_summary": (
            "Harry Potter, un băiat orfan crescut într-un mediu ostil, află că este vrăjitor și este admis la Hogwarts. "
            "Acolo descoperă prietenia, magia și misterele legate de trecutul său și de puterea întunecată care i-a distrus familia. "
            "Alături de Ron și Hermione, el încearcă să protejeze Piatra Filosofală. "
            "Romanul combină aventura, formarea identității și valoarea loialității."
        ),
    },
    {
        "title": "The Book Thief",
        "author": "Markus Zusak",
        "themes": ["război", "umanitate", "prieteni", "pierdere", "cărți"],
        "short_summary": (
            "În Germania nazistă, Liesel găsește refugiu în cărți și în oamenii care o iubesc. "
            "În mijlocul războiului, cuvintele devin o formă de rezistență și supraviețuire. "
            "Romanul explorează compasiunea, trauma și puterea poveștilor."
        ),
        "full_summary": (
            "The Book Thief urmărește viața lui Liesel Meminger în timpul celui de-Al Doilea Război Mondial. "
            "Pe fundalul terorii naziste, ea învață să citească și începe să fure cărți, găsind în ele sens și speranță. "
            "Relațiile cu familia adoptivă, cu prietenii și cu evreul ascuns în pivniță conturează o poveste profund umană. "
            "Este un roman despre pierdere, rezistență și puterea limbajului."
        ),
    },
    {
        "title": "All Quiet on the Western Front",
        "author": "Erich Maria Remarque",
        "themes": ["război", "traumă", "supraviețuire", "prietenie", "deziluzie"],
        "short_summary": (
            "Romanul urmărește experiența brutală a unor tineri soldați pe frontul Primului Război Mondial. "
            "Entuziasmul inițial este înlocuit de teamă, pierdere și dezumanizare. "
            "Cartea arată costul psihologic și moral al războiului."
        ),
        "full_summary": (
            "Paul Bäumer și colegii săi ajung pe front plini de idealuri, dar realitatea războiului le distruge rapid orice iluzie. "
            "Viața în tranșee, moartea constantă și lipsa de sens a conflictului îi transformă profund. "
            "Romanul evidențiază legăturile de camaraderie, dar și trauma profundă a generației pierdute. "
            "Este una dintre cele mai puternice cărți anti-război din literatura modernă."
        ),
    },
    {
        "title": "Dune",
        "author": "Frank Herbert",
        "themes": ["politică", "putere", "destin", "ecologie", "război"],
        "short_summary": (
            "Paul Atreides ajunge pe planeta Arrakis, unde resursa cea mai valoroasă din univers provoacă conflicte majore. "
            "Povestea combină politică, religie, supraviețuire și război. "
            "Romanul explorează liderii, profețiile și efectele puterii."
        ),
        "full_summary": (
            "Dune urmărește ascensiunea lui Paul Atreides după ce familia sa este implicată într-un conflict mortal pentru controlul planetei Arrakis. "
            "Această lume deșertică este singura sursă a mirodeniei, o resursă esențială pentru imperiu. "
            "Paul trece printr-o transformare profundă, între destin personal, supraviețuire și putere politică. "
            "Cartea tratează teme precum ecologia, religia, manipularea și războiul."
        ),
    },
    {
        "title": "The Little Prince",
        "author": "Antoine de Saint-Exupéry",
        "themes": ["prietenie", "sensul vieții", "copilărie", "imaginație", "emoție"],
        "short_summary": (
            "Micul Prinț călătorește de pe o planetă pe alta și întâlnește personaje care reflectă defectele lumii adulte. "
            "Prin discuțiile sale simple, dar profunde, descoperim valoarea iubirii și a responsabilității. "
            "Este o poveste delicată despre prietenie și esențial."
        ),
        "full_summary": (
            "Povestea începe cu întâlnirea dintre un pilot și un băiat misterios venit de pe o altă planetă. "
            "Pe măsură ce Micul Prinț își povestește călătoriile, cititorul descoperă o reflecție sensibilă asupra iubirii, singurătății și sensului vieții. "
            "Relația sa cu vulpea rămâne una dintre cele mai cunoscute lecții despre prietenie și responsabilitate. "
            "Este o carte poetică, simplă în aparență, dar profund filosofică."
        ),
    },
    {
        "title": "To Kill a Mockingbird",
        "author": "Harper Lee",
        "themes": ["justiție", "moralitate", "copilărie", "rasism", "empatie"],
        "short_summary": (
            "Scout Finch observă lumea adulților într-un orășel din sudul Statelor Unite, unde tatăl ei apără un om acuzat pe nedrept. "
            "Romanul pune în contrast inocența copilăriei cu nedreptatea socială. "
            "Temele principale sunt empatia, dreptatea și curajul moral."
        ),
        "full_summary": (
            "Prin ochii lui Scout Finch, cititorul asistă la tensiunile rasiale și morale dintr-o comunitate americană. "
            "Tatăl ei, Atticus Finch, acceptă să apere un bărbat de culoare acuzat pe nedrept, devenind un model de integritate. "
            "Cartea explorează felul în care prejudecățile afectează societatea și formarea morală a copiilor. "
            "Este un roman despre empatie, curaj civic și justiție."
        ),
    },
    {
        "title": "Pride and Prejudice",
        "author": "Jane Austen",
        "themes": ["dragoste", "familie", "orgoliu", "clasă socială", "relații"],
        "short_summary": (
            "Elizabeth Bennet navighează presiunile sociale, așteptările familiei și relația complicată cu Mr. Darcy. "
            "Romanul combină ironia, romantismul și critica socială. "
            "Tema centrală este depășirea prejudecăților și înțelegerea reală a celuilalt."
        ),
        "full_summary": (
            "Pride and Prejudice urmărește relațiile familiale și romantice ale lui Elizabeth Bennet într-o societate dominată de statut și aparențe. "
            "Interacțiunea ei cu Mr. Darcy evoluează de la neîncredere și orgoliu la respect și iubire. "
            "Romanul examinează greșelile de judecată, convențiile sociale și independența feminină. "
            "Este o poveste despre maturizare emoțională și despre cum orgoliul și prejudecata pot distorsiona adevărul."
        ),
    },
    {
        "title": "The Alchemist",
        "author": "Paulo Coelho",
        "themes": ["călătorie", "destin", "visuri", "spiritualitate", "curaj"],
        "short_summary": (
            "Santiago pleacă în căutarea unei comori, dar drumul îl învață să se cunoască pe sine. "
            "Fiecare întâlnire devine o lecție despre sens, curaj și semnele vieții. "
            "Romanul are o dimensiune simbolică și inspirațională puternică."
        ),
        "full_summary": (
            "The Alchemist spune povestea lui Santiago, un tânăr păstor care pornește într-o călătorie pentru a-și urma legenda personală. "
            "Pe drum întâlnește oameni și situații care îl învață să asculte lumea, inima și propriul destin. "
            "Cartea combină aventura cu reflecția spirituală și ideea că marile comori nu sunt doar materiale. "
            "Este un roman despre curaj, sens și transformare interioară."
        ),
    },
]


book_summaries_dict: dict[str, str] = {
    book["title"]: book["full_summary"]
    for book in BOOKS
}


def get_summary_by_title(title: str) -> str:
    return book_summaries_dict.get(
        title,
        f"Nu am găsit un rezumat complet pentru titlul exact: {title}"
    )


def build_search_text(book: Book) -> str:
    return (
        f"Title: {book['title']}\n"
        f"Author: {book['author']}\n"
        f"Themes: {', '.join(book['themes'])}\n"
        f"Short summary: {book['short_summary']}\n"
        f"Full summary: {book['full_summary']}"
    )