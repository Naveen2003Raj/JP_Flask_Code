/* =========================================================================
   SITE TRANSLATIONS  (en / ta)

   Every visible string lives here. Both languages must have the same keys.

   Shared sections used by several pages:
     common       - small labels (View Details, By, View More ...)
     enquiry      - enquiry form fields + messages (home modal + book page)
     contactModal - home page contact modal heading
     booksPage    - book details page
     worksPage    - works page hero + static press cards
     categories   - category names (home cards AND works page tabs)
   ========================================================================= */

const translations = {

    /* =====================================================================
       ENGLISH
       ===================================================================== */
    en: {

        /* ---------- Home hero ---------- */
        tag: "Official Author Portfolio",
        name: "Jeeva Ponnuchamy",
        roles: ["Filmmaker", "Editor", "Writer", "Poet", "Tutor", "Documentation", "Photographer", "Videographer"],
        quote: "Every story begins with a single thought. My passion is transforming ideas into words that connect, inspire, and endure.",
        description: "For over a decade, I have explored storytelling through books, screenplays, and creative writing. My work celebrates imagination, human emotion, and the timeless power of stories.",

        /* ---------- Home: about ---------- */
        about: {
            Abouttag: "Biography",
            title: "Meet the Author",
            paragraph1:
                "Writing is more than arranging words on a page—it is about creating experiences that resonate with readers. Through books, scripts, and creative projects, I strive to tell stories that inspire thought, emotion, and meaningful conversations.",
            paragraph2:
                "A First Class Honours graduate of the prestigious <strong>MGR Government Film and Television Institute of Tamil Nadu</strong>, Jeeva Ponnuchamy has spent over a decade shaping stories across medium boundaries—from editing 60+ short films and 13 documentaries to publishing pioneering books in Tamil literature.",
            paragraph3:
                "His dedication to cinema and literature bridges technical mastery with deep human empathy, inspiring both young readers and upcoming film directors across Tamil Nadu."
        },

        /* ---------- About page ---------- */
        aboutPage: {
            hero: {
                tag: "Detailed Biography",
                title: "Seventeen Years Behind the Cut & On the Page",
                desc: "From a First Class Honours diploma at M.G.R. Film and Television Institute to a National Film Award, two published Tamil books, and forty-plus short film workshops taught across Tamil Nadu."
            },

            narrative: {
                block1: {
                    tag: "Roots & Origins",
                    title: "A Tamil Nadu Beginning",
                    p1: "Jeeva Ponnuchamy’s journey begins in <strong>Tamil Nadu</strong>, where an early pull toward literature, regional storytelling, and Tamil syntax set the groundwork for his artistic life. Long before stepping into a professional editing suite or manuscript room, he developed a deep fascination with how stories capture human vulnerability.",
                    p2: "Reading classic Tamil literature alongside global film screenplays, Jeeva recognized early on that whether on screen or on paper, storytelling relies on the exact same core element: <em>timing, restraint, and emotional clarity</em>."
                },
                block2: {
                    tag: "Film Academy Training",
                    title: "M.G.R. Film & Television Institute",
                    p1: "Between <strong>2006 and 2009</strong>, Jeeva completed the <strong>D.F.Tech Diploma in Film Editing and Television Production</strong> at the <strong>M.G.R. Film and Television Institute, Tamil Nadu</strong>, graduating with <strong>First Class (Honours)</strong>.",
                    p2: "During these formative years, editing ceased to be merely cutting video tape or digital clips; it became a philosophy of visual rhythm. Under veteran mentors, he mastered the art of pace, continuity, spatial awareness, and silent transitions—principles that would later inform his literary prose as well. He is comfortable working across Final Cut Pro 7 & X, Avid Media Composer, Adobe Premiere Pro CC, and DaVinci Resolve, on both PC and Mac."
                },
                block3: {
                    tag: "The Edit Suite",
                    title: "Seventeen Years, 60+ Short Films & a National Award",
                    p1: "Following his graduation, Jeeva embarked on a prolific career inside film edit suites across Chennai and Tamil Nadu — first as Video Editor and Assistant Director on freelance projects (2009–2010), then as Video Editor at <strong>Sathiyam Television</strong> (2011–2012). He has since edited <strong>over sixty student short films</strong>, shaping the early works of upcoming directors, and cut more than a dozen documentaries and features frame by frame, including the independent feature <strong>Pragamiyam</strong> as Associate Editor.",
                    p2: "His finishing work on <strong>“Yazhpanam Thedchanamoorthy — Music Beyond Boundaries”</strong> — final cut, colour correction and titling — won <strong>Best Arts/Cultural Film at the 63rd National Film Awards (2016)</strong>. He also holds the <strong>Best Editor Award</strong> for “Kongu Ther Vaazhkkai” and a <strong>Special Jury Award</strong> for “Kaiyoottu Kelaai,” both at the Neyveli Short Film Festival (2014).",
                    p3: "His technical precision also brought social impact to screen, editing official public-interest documentaries — <strong>Blue Hills Tribes</strong> for the Tamil Nadu Tribal Welfare Department, and a soil-fertility awareness film for the Tamil Nadu Department of Agriculture, Farmers' Welfare.",
                    quote: "“Good editing is invisible. The viewer should never feel the cut—they should only feel the rhythm of human emotion unfolding.”"
                },
                block4: {
                    tag: "Literary Contributions",
                    title: "Pioneering Tamil Cinema Craft Books & Poetry",
                    p1: "In <strong>October 2018</strong>, Jeeva achieved a milestone by authoring <strong>“Film Editing: Art and Aesthetics”</strong> (Nizhal–Pathiyam Publications) — a Tamil-language book on the craft of editing that filled a major educational gap for aspiring Tamil filmmakers, and was submitted to the <strong>66th National Film Awards</strong> under the <em>Best Book on Cinema</em> category.",
                    p2: "In <strong>January 2020</strong>, he followed with <strong>“Puthann Mazhiththa Meesai”</strong> (Murankalari Publications), a collected volume of Tamil poetry. His poem “Azhaippukal” was published in <strong>Ananda Vikatan (May 2018)</strong>, and he has written regularly for Nizhal Cinema Magazine and The Times Tamil since 2010. Since <strong>September 2017</strong>, he has been an <strong>Associate Member of the South Indian Film Writer's Association</strong>, Chennai."
                },
                block5: {
                    tag: "Mentorship & Beyond",
                    title: "Instructor Across 40+ Workshops",
                    p1: "Beyond editing suites and publishing houses, Jeeva is deeply committed to nurturing the next generation of storytellers. As <strong>Film Editing Faculty at Nizhal Pathiyam Film Academy (2013–2016)</strong>, he taught five sequential batches of the Nizhal Film Editing Course, and served as Film Editing Instructor and Video Editor across more than a dozen Nizhal-Pathiyam Short Film Workshops in Chennai, Puducherry, Coimbatore, Salem, Theni, and at Sakthi Polytechnic College, Bavani.",
                    p2: "He later returned as <strong>Film Direction & Screenplay Writing Lecturer</strong> at Chennai Film School (2020–2021) and Nizhal Pathiyam Film Academy (2022–2023), and served on the <strong>judge panel of the 7th Chennai International Documentary and Short Film Festival (2019)</strong>. Today, alongside freelance editing and script writing since 2017, he continues mentoring emerging editors and writers."
                }
            },

            timeline: {
                tag: "Chronological Record",
                title: "Detailed Life & Journey Timeline",
                desc: "A complete chronological overview of places, training, publications, and honors."
            },

            timelineNodes: {
                node1: { title: "Roots in Tamil Literature & Storytelling", desc: "Grew up in Tamil Nadu with an early passion for reading classic fiction, Tamil poetry, and exploring local cinema." },
                node2: { title: "MGR Film & Television Institute Training", desc: "Enrolled at the MGR Government Film & Television Institute of Tamil Nadu. Graduated with First Class Honours in Film Editing." },
                node3: { title: "Video Editor & Assistant Director", desc: "Began his professional career as a freelance video editor and assistant director, right after graduating with First Class Honours." },
                node4: { title: "Video Editor, Sathiyam Television", desc: "Worked as Video Editor at Sathiyam Television, Sathiyam Media Vision Private Ltd, Chennai." },
                node5: { title: "Film Editing Faculty & 60+ Short Films", desc: "Served as Film Editing Faculty at Nizhal Pathiyam Film Academy, instructing across a dozen short film workshops in Chennai, Puducherry, Coimbatore, Salem, Theni and Bavani, and cutting government documentaries for the Tribal Welfare and Agriculture departments." },
                node6: { title: "63rd National Film Award", desc: "'Yazhpanam Thedchanamoorthy — Music Beyond Boundaries', finished and titled by Jeeva, won Best Arts/Cultural Film at the 63rd National Film Awards." },
                node7: { title: "Freelance Editor, Writer & SIFWA Member", desc: "Began freelance work as Video Editor & Script Writer, and became an Associate Member (M.No. 1663) of the South Indian Film Writer's Association, Chennai." },
                node8: { title: "First Book & Ananda Vikatan Poem", desc: "Published 'Film Editing: Art and Aesthetics' (Nizhal-Pathiyam Publications) and had his poem 'Azhaippukal' featured in Ananda Vikatan." },
                node9: { title: "Festival Judge & Theatre Festival Trailer", desc: "Served on the judge panel of the 7th Chennai International Documentary and Short Film Festival, and cut the promotion trailer for the South Indian People's Theatre Festival." },
                node10: { title: "Poetry Collection & Chennai Film School", desc: "Released 'Puthann Mazhiththa Meesai' (Murankalari Publications) and joined Chennai Film School as Film Direction & Screenplay Writing Lecturer." },
                node11: { title: "Soru, Flood & Literary Honours", desc: "Edited the documentaries 'Soru' (2021) and 'Flood' (2023), cut the Chennai Book Fair promotion trailer, and received a Certificate of Appreciation for a short story from the Tamilnadu Progressive Writers and Artists Association." },
                node12: { title: "Mentorship, Screenwriting & New Manuscripts", desc: "Continuing as Film Direction & Screenplay Writing Lecturer at Nizhal Pathiyam Film Academy, freelance editing, writing literary essays, and preparing upcoming manuscripts." }
            }
        },

        /* ---------- Home: recognition timeline ---------- */
        journey: {
            header: {
                tag: "Milestones",
                title: "Recognition",
                desc: "A visual chronicle of creative growth, publications, and cinematic milestones."
            },
            nodes: {
                node1: { year: "2009", title: "Graduated & First Bylines", desc: "Graduated with First Class Honours in Film Editing from M.G.R. Film and Television Institute, and began writing film-society articles alongside freelance editing work." },
                node2: { year: "2012", title: "Nizhal Cinema Magazine Columnist", desc: "Began a long-running series of essays in Nizhal Cinema Magazine, starting with 'City of God', building a voice in Tamil film criticism." },
                node3: { year: "2016", title: "National Film Award Win", desc: "Edited 'Yazhpanam Thedchanamoorthy — Music Beyond Boundaries', winner of Best Arts/Cultural Film at the 63rd National Film Awards." },
                node4: { year: "2018", title: "First Book & SIFWA Membership", desc: "Published 'Film Editing: Art and Aesthetics', India's first Tamil-language book on the craft, and had the poem 'Azhaippukal' featured in Ananda Vikatan." },
                node5: { year: "2020", title: "Poetry Collection Published", desc: "Released 'Puthann Mazhiththa Meesai', a Tamil poetry collection, through Murankalari Publications." },
                node6: { year: "2023", title: "Documentaries & Recognition", desc: "Edited the documentaries 'Soru' and 'Flood', received a Certificate of Appreciation for a short story, and served on the judge panel of the Chennai International Documentary & Short Film Festival." },
                node7: { year: "Today", title: "Continuing New Stories", desc: "Freelance video editing and script writing, penning new fiction manuscripts, and mentoring upcoming writers and editors." }
            }
        },

        /* ---------- Category names + home "Explore my works" cards ----------
           categories.tabs is ALSO used by the works page tabs */
        categories: {
            header: {
                tag: "Explore Portfolio",
                title: "Categories of Works",
                desc: "Discover editing, writing, teaching, books, and cinema work across diverse formats."
            },

            tabs: {
                viewAll: "View All",
                editor: "Editor",
                writer: "Writer",
                tutor: "Tutor",
                scriptwriter: "Script Writer",
                books: "Books",
                judge: "Judge",
                shortFilms: "Short Film / Documentary",
                poem: "Poem",
                article: "Article"
            },

            editor: {
                title: "Editor",
                desc: "Film and video editing work, shaping raw footage into finished stories.",
                view: "View Editing Works →"
            },
            writer: {
                title: "Writer",
                desc: "Writing across formats, from essays to creative pieces.",
                view: "View Writing →"
            },
            tutor: {
                title: "Tutor",
                desc: "Guest lectures and workshops on cinema, editing, writing and storytelling.",
                view: "View Lectures →"
            },
            scriptwriter: {
                title: "Script Writer",
                desc: "Screenplays and scripts developed for films and documentaries.",
                view: "View Scripts →"
            },
            books: {
                title: "Books",
                desc: "Published Tamil books, available to read and enquire about.",
                view: "View Books →"
            },
            judge: {
                title: "Judge",
                desc: "Jury and judging roles at film festivals and creative competitions.",
                view: "View Judging →"
            },
            shortFilms: {
                title: "Short Film / Documentary",
                desc: "Short films and documentaries, with credits and project details.",
                view: "View Films →"
            },
            poem: {
                title: "Poem",
                desc: "A collection of contemporary Tamil poems.",
                view: "View Poems →"
            },
            article: {
                title: "Article",
                desc: "Cinema essays and press coverage.",
                view: "View Articles →"
            }
        },

        /* ---------- Home: achievements ---------- */
        achievements: {
            tag: "Impact & Reach",
            title: "Achievements & Recognition",
            desc: "Key accomplishments across years of writing, editing, and mentorship.",

            publishedWorks: "Published Works",
            yearsWriting: "Years of Writing",
            awardsHonors: "Awards & Honors",
            readersStudents: "Readers & Students"
        },

        /* ---------- Home: news ---------- */
        news: {
            tag: "Activity Log",
            title: "Latest News & Updates",
            viewAll: "View All Updates →",

            article1: {
                tag: "Book Launch",
                title: "New Edition: Film Editing Craft",
                desc: "Revised hardcover edition launched with updated chapters on digital workflows and narrative rhythm.",
                date: "October 2025"
            },
            article2: {
                tag: "Literary Event",
                title: "Keynote Speaker at Book Festival",
                desc: "Delivered an insightful lecture on 'Screenwriting and the Written Word' at the annual literary fair.",
                date: "January 2026"
            },
            article3: {
                tag: "Interview",
                title: "In Conversation: Screen & Page",
                desc: "Feature interview discussing the cross-pollination between film editing precision and fiction writing.",
                date: "March 2026"
            }
        },

        /* ---------- Home: contact call-to-action ---------- */
        contact: {
            tag: "Let's Connect",
            title: "Have a Publishing Opportunity, Speaking Invitation, or Collaboration in Mind?",
            desc: "I am always open to discussing new manuscripts, film screenplays, literary workshops, or speaking engagements.",
            button: "Contact Jeeva Ponnuchamy →"
        },

        /* ---------- Home: testimonials (cards come from the database) ---------- */
        testimonials: {
            tag: "Endorsements",
            title: "What Readers & Collaborators Say",
            desc: "Reflections from publishers, readers, and fellow storytellers.",
            viewDetails: "View Details →"
        },

        /* ---------- Footer ---------- */
        footer: {
            name: "Jeeva Ponnuchamy",
            description: "Author, Storyteller, Screenwriter & Film Editor based in Tamil Nadu, India.",

            quickLinks: "Quick Links",

            about: "About",
            works: "Works",
            journey: "Journey",
            explore: "Explore",
            contact: "Contact",

            socialMedia: "Social Media",
            getInTouch: "Get in Touch",

            copyright: "© 2026 Jeeva Ponnuchamy. All rights reserved.",
            crafted: "Crafted By VIP25 IT Solutions"
        },

        /* ---------- Gallery page (cards come from the database) ---------- */
        galleryPage: {
            hero: {
                tag: "Visual Archives",
                title: "Photography & Visual Stories",
                subtitle: "Film, Digital, Events, Travel & Personal",
                description:
                    "A curated visual archive featuring film photography, digital work, published projects, workshops, award ceremonies, events, travel and personal photographs."
            },

            tabs: {
                filmBlackWhite: "Film Black & White",
                filmColour: "Film Colour",
                digital: "Digital",
                published: "Published",
                filmWorkshop: "Film Workshop",
                awardCeremony: "Award Ceremony",
                events: "Events",
                travel: "Travel",
                personal: "Personal",
                viewAll: "View All",
                viewLess: "View Less"
            }
        },

        /* ---------- Article page ---------- */
        articlePage: {
            fullArticle: "Full Article",
            notFound: "Not Found",
            articleNotFound: "Article Not Found",
            viewAllArticles: "View All Articles →"
        },

        /* ---------- Works page: hero + static press cards ---------- */
        worksPage: {
            hero: {
                tag: "Portfolio Showcase",
                title: "Books, Interviews, Short Films & Articles",
                subtitle: "Works, interviews, short films and articles",
                description:
                    "Explore published literature, live interviews on film editing craft, documentary projects, student short film editing credits, and cinema essays and articles."
            },

            cards: {
                press1: {
                    badge: "Press Coverage",
                    year: "Hindu Tamil",
                    title: "Hindu Tamil — Literature",
                    description: "Feature coverage of Jeeva Ponnuchamy's work published in Hindu Tamil's literature section.",
                    action: "Read Article ↗"
                },
                press2: {
                    badge: "Press Coverage",
                    year: "Hindu Tamil · 2018",
                    title: "Hindu Talkies — Cinema",
                    description: "Coverage in Hindu Tamil's 'Hindu Talkies' cinema supplement.",
                    action: "Read Article ↗"
                },
                press3: {
                    badge: "Press Coverage",
                    year: "Hindu Tamil",
                    title: "Hindu Tamil — Literature",
                    description: "Feature coverage of Jeeva Ponnuchamy's work published in Hindu Tamil's literature section.",
                    action: "Read Article ↗"
                },
                press4: {
                    badge: "Press Coverage",
                    year: "Dinamani · 2019",
                    title: "Dinamani — கவனியுங்கள்",
                    description: "Coverage in Dinamani, January 2019 (Chennai edition).",
                    action: "Read Article ↗"
                }
            }
        },

        /* ---------- Book details page ---------- */
        booksPage: {
            back: "← Back to Books",
            badge: "Book",
            enquire: "Enquire now",
            about: "About the book",
            enquiryTitle: "Enquire about this book",
            send: "Send enquiry",
            notFound: "This book could not be found."
        },

        /* ---------- Enquiry form (home modal + book page) ---------- */
        enquiry: {
            firstName: "First name *",
            lastName: "Last name *",
            phone: "Phone number *",
            email: "Email (optional)",
            message: "Message *",
            sending: "Sending…",
            required: "Please fill in your first name, last name, phone number and message.",
            success: "Thank you! We have received your enquiry and will contact you soon.",
            fail: "Could not send your enquiry. Please try again."
        },

        /* ---------- Home contact modal heading ---------- */
        contactModal: {
            title: "Contact Jeeva Ponnuchamy",
            sub: "Send your enquiry and we will get back to you soon.",
            send: "Enquire Now"
        },

        /* ---------- Small labels shared by works / books / home ---------- */
        common: {
            details: "View Details",
            openLink: "Open link →",
            by: "By",
            empty: "Nothing added here yet.",
            viewMore: "View More",
            viewLess: "View Less",
            cinemaEssay: "Cinema Essay",
            viewArticle: "View Article"
        }
    },


    /* =====================================================================
       TAMIL
       ===================================================================== */
    ta: {

        /* ---------- Home hero ---------- */
        tag: "அதிகாரப்பூர்வ எழுத்தாளர் தளம்",
        name: "ஜீவா பொன்னுச்சாமி",
        roles: ["திரைப்படத் தயாரிப்பாளர்", "படத்தொகுப்பாளர்", "எழுத்தாளர்", "கவிஞர்", "பயிற்றுநர்", "ஆவணப்பதிவு", "புகைப்படக் கலைஞர்", "ஒளிப்பதிவாளர்"],
        quote: "ஒவ்வொரு கதையும் ஒரு எண்ணத்தில் தொடங்குகிறது. எண்ணங்களை, இணைக்கும், ஊக்கமளிக்கும், நிலைத்திருக்கும் சொற்களாக மாற்றுவதே என் ஆர்வம்.",
        description: "ஒரு தசாப்தத்திற்கும் மேலாக, புத்தகங்கள், திரைக்கதைகள் மற்றும் படைப்பு எழுத்து மூலம் கதை சொல்லலை ஆராய்ந்து வருகிறேன். என் படைப்புகள் கற்பனை, மனித உணர்வுகள் மற்றும் கதைகளின் காலம் கடந்த சக்தியைக் கொண்டாடுகின்றன.",

        /* ---------- Home: about ---------- */
        about: {
            Abouttag: "சுயசரிதை",
            title: "எழுத்தாளரை சந்திக்க",
            paragraph1:
                "எழுத்து என்பது ஒரு பக்கத்தில் சொற்களை அடுக்குவது மட்டுமல்ல—அது வாசகர்களுடன் ஒத்திசைவான அனுபவங்களை உருவாக்குவது. புத்தகங்கள், திரைக்கதைகள் மற்றும் படைப்பு திட்டங்கள் மூலம், சிந்தனை, உணர்வு மற்றும் அர்த்தமுள்ள உரையாடல்களைத் தூண்டும் கதைகளைச் சொல்ல முயற்சிக்கிறேன்.",
            paragraph2:
                "MGR அரசு திரைப்பட மற்றும் தொலைக்காட்சி நிறுவனத்தில் முதல் வகுப்பு சிறப்புடன் பட்டம் பெற்ற <strong>ஜீவா பொன்னுச்சாமி</strong>, ஒரு தசாப்தத்திற்கும் மேலாக ஊடக எல்லைகளைத் தாண்டி கதைகளை வடிவமைத்து வருகிறார்.",
            paragraph3:
                "சினிமா மற்றும் இலக்கியத்தின் மீதான அவரது அர்ப்பணிப்பு தொழில்நுட்ப திறமையை ஆழ்ந்த மனித பரிவுடன் இணைக்கிறது, தமிழ்நாடு முழுவதும் இளம் வாசகர்களையும் வரவிருக்கும் திரைப்பட இயக்குநர்களையும் ஊக்குவிக்கிறது."
        },

        /* ---------- About page ---------- */
        aboutPage: {
            hero: {
                tag: "விரிவான சுயசரிதை",
                title: "பதினேழு ஆண்டுகள் படத்தொகுப்பிலும் பக்கங்களிலும்",
                desc: "எம்.ஜி.ஆர். திரைப்பட & தொலைக்காட்சி நிறுவனத்தில் முதல் வகுப்பு பெருமையுடன் தொடங்கி, தேசிய திரைப்பட விருது, இரண்டு தமிழ் நூல்கள், மற்றும் தமிழ்நாடு முழுவதும் நாற்பதுக்கும் மேற்பட்ட குறும்பட பயிலரங்குகள் வரை."
            },

            narrative: {
                block1: {
                    tag: "வேர்களும் தொடக்கமும்",
                    title: "தமிழ்நாட்டில் ஒரு தொடக்கம்",
                    p1: "ஜீவா பொன்னுச்சாமியின் பயணம் <strong>தமிழ்நாட்டில்</strong> தொடங்குகிறது, அங்கு இலக்கியம், பிராந்திய கதைசொல்லல் மற்றும் தமிழ் மொழி அமைப்பு மீதான ஆரம்பகால ஈர்ப்பு அவரது கலை வாழ்க்கைக்கு அடித்தளமிட்டது. ஒரு தொழில்முறை படத்தொகுப்பு அறையிலோ கையெழுத்துப் பிரதி அறையிலோ காலடி எடுத்து வைப்பதற்கு நீண்ட காலத்திற்கு முன்பே, கதைகள் மனித பலவீனத்தை எவ்வாறு பிடிக்கின்றன என்பதில் ஆழ்ந்த ஈர்ப்பை வளர்த்துக் கொண்டார்.",
                    p2: "பாரம்பரிய தமிழ் இலக்கியத்தை உலகளாவிய திரைப்பட திரைக்கதைகளுடன் இணைத்து வாசித்ததன் மூலம், திரையிலோ காகிதத்திலோ கதைசொல்லல் ஒரே மையக் கூறுகளை—<em>நேரம், கட்டுப்பாடு, உணர்வுத் தெளிவு</em>—சார்ந்திருக்கிறது என்பதை ஜீவா ஆரம்பத்திலேயே உணர்ந்தார்."
                },
                block2: {
                    tag: "திரைப்பட கல்வி பயிற்சி",
                    title: "எம்.ஜி.ஆர். திரைப்பட மற்றும் தொலைக்காட்சி நிறுவனம்",
                    p1: "<strong>2006 முதல் 2009 வரை</strong>, ஜீவா <strong>தமிழ்நாடு எம்.ஜி.ஆர். திரைப்பட மற்றும் தொலைக்காட்சி நிறுவனத்தில்</strong> படத்தொகுப்பு மற்றும் தொலைக்காட்சி தயாரிப்பில் <strong>டி.எஃப்.டெக் டிப்ளமோவை</strong> <strong>முதல் வகுப்பு (சிறப்பு)</strong> பெருமையுடன் முடித்தார்.",
                    p2: "இந்த வடிவமைப்பு ஆண்டுகளில், படத்தொகுப்பு வெறும் வீடியோ டேப் அல்லது டிஜிட்டல் கிளிப்களை வெட்டுவதாக இல்லாமல், காட்சி தாளத்தின் தத்துவமாக மாறியது. அனுபவமிக்க வழிகாட்டிகளின் கீழ், வேகம், தொடர்ச்சி, இடவெளி உணர்வு, மற்றும் அமைதியான மாற்றங்களின் கலையில் தேர்ச்சி பெற்றார்—இவை பின்னர் அவரது இலக்கிய உரைநடையையும் வடிவமைத்தன. அவர் Final Cut Pro 7 & X, Avid Media Composer, Adobe Premiere Pro CC, மற்றும் DaVinci Resolve ஆகியவற்றில், PC மற்றும் Mac இரண்டிலும் இயல்பாக பணிபுரிகிறார்."
                },
                block3: {
                    tag: "படத்தொகுப்பு அறை",
                    title: "பதினேழு ஆண்டுகள், 60+ குறும்படங்கள் & தேசிய விருது",
                    p1: "பட்டம் பெற்ற பிறகு, ஜீவா சென்னை மற்றும் தமிழ்நாடு முழுவதும் படத்தொகுப்பு அறைகளில் ஒரு வளமான தொழில் பயணத்தைத் தொடங்கினார் — முதலில் சுயாதீன திட்டங்களில் காணொளி தொகுப்பாளராகவும் உதவி இயக்குநராகவும் (2009–2010), பின்னர் <strong>சத்தியம் தொலைக்காட்சியில்</strong> காணொளி தொகுப்பாளராகவும் (2011–2012). அதன் பிறகு <strong>அறுபதுக்கும் மேற்பட்ட மாணவர் குறும்படங்களைத்</strong> தொகுத்து, வரவிருக்கும் இயக்குநர்களின் ஆரம்பகால படைப்புகளை வடிவமைத்தார், மேலும் <strong>ப்ரகாமியம்</strong> எனும் சுயாதீன திரைப்படத்தில் இணை தொகுப்பாளராக உள்ளிட்ட பன்னிரண்டுக்கும் மேற்பட்ட ஆவணப்படங்கள் மற்றும் திரைப்படங்களை ஃப்ரேம் பை ஃப்ரேமாக தொகுத்தார்.",
                    p2: "<strong>“யாழ்ப்பாணம் தேட்சணாமூர்த்தி — இசை எல்லைகளைத் தாண்டி”</strong> ஆவணப்படத்தின் இறுதி தொகுப்பு, வண்ண திருத்தம் மற்றும் தலைப்பு வடிவமைப்பு ஆகியவற்றிற்காக <strong>63வது தேசிய திரைப்பட விருதுகளில் (2016) சிறந்த கலை/பண்பாட்டு படத்திற்கான விருதை</strong> வென்றார். மேலும், நெய்வேலி குறும்பட விழாவில் (2014) “கொங்கு தேர் வாழ்க்கை” படத்திற்கான <strong>சிறந்த தொகுப்பாளர் விருதையும்</strong>, “கையூட்டு களை” படத்திற்கான <strong>சிறப்பு நடுவர் விருதையும்</strong> பெற்றுள்ளார்.",
                    p3: "அவரது தொழில்நுட்பத் துல்லியம் திரையில் சமூக தாக்கத்தையும் கொண்டு வந்தது — தமிழ்நாடு பழங்குடியினர் நல துறைக்கான <strong>“ப்ளூ ஹில்ஸ் ட்ரைப்ஸ்”</strong> மற்றும் தமிழ்நாடு வேளாண்மை, விவசாயிகள் நல துறைக்கான மண் வளம் விழிப்புணர்வு படம் உள்ளிட்ட அரசு பொது நல ஆவணப்படங்களைத் தொகுத்தார்.",
                    quote: "“நல்ல படத்தொகுப்பு கண்ணுக்குத் தெரியாது. பார்வையாளர் வெட்டை உணரக்கூடாது—அவர்கள் மனித உணர்வின் தாளத்தை மட்டுமே உணர வேண்டும்.”"
                },
                block4: {
                    tag: "இலக்கிய பங்களிப்புகள்",
                    title: "தமிழ் சினிமா கைவினை நூல்கள் & கவிதைகளின் முன்னோடி",
                    p1: "<strong>2018 அக்டோபரில்</strong>, ஜீவா <strong>“படத்தொகுப்பு: கலையும் அழகியலும்”</strong> (நிழல்–பதியம் பப்ளிகேஷன்ஸ்) எனும் நூலை எழுதி ஒரு மைல்கல்லை எட்டினார் — இது தமிழ் திரைப்பட ஆர்வலர்களுக்கான ஒரு முக்கிய கல்வி இடைவெளியை நிரப்பிய படத்தொகுப்பு கலை பற்றிய தமிழ் மொழி நூலாகும், மேலும் இது <strong>66வது தேசிய திரைப்பட விருதுகளில்</strong> <em>சிறந்த சினிமா நூல்</em> பிரிவின் கீழ் சமர்ப்பிக்கப்பட்டது.",
                    p2: "<strong>2020 ஜனவரியில்</strong>, “<strong>புதன் மழித்த மீசை</strong>” (முரண்கலரி பப்ளிகேஷன்ஸ்) எனும் தமிழ் கவிதைத் தொகுப்பை வெளியிட்டார். அவரது “அழைப்புகள்” கவிதை <strong>ஆனந்த விகடனில் (மே 2018)</strong> வெளியானது, மேலும் 2010 முதல் நிழல் சினிமா இதழுக்கும் தி டைம்ஸ் தமிழுக்கும் தொடர்ந்து எழுதி வருகிறார். <strong>2017 செப்டம்பர்</strong> முதல், சென்னை <strong>தென்னிந்திய திரைப்பட எழுத்தாளர் சங்கத்தின் இணை உறுப்பினராக</strong> உள்ளார்."
                },
                block5: {
                    tag: "வழிகாட்டுதலும் அதற்கு அப்பாலும்",
                    title: "40+ பயிலரங்குகளில் பயிற்றுவிப்பாளர்",
                    p1: "படத்தொகுப்பு அறைகளுக்கும் வெளியீட்டு நிறுவனங்களுக்கும் அப்பால், அடுத்த தலைமுறை கதைசொல்லிகளை வளர்ப்பதில் ஜீவா ஆழ்ந்த அர்ப்பணிப்புடன் உள்ளார். <strong>நிழல் பதியம் திரைப்பட அகாடமியில் (2013–2016)</strong> படத்தொகுப்பு பீடமாக, நிழல் படத்தொகுப்பு பாடத்தின் ஐந்து தொடர் தொகுதிகளுக்கு கற்பித்தார், மேலும் சென்னை, புதுச்சேரி, கோயம்புத்தூர், சேலம், தேனி மற்றும் பவானியில் உள்ள சக்தி பாலிடெக்னிக் கல்லூரி ஆகிய இடங்களில் பன்னிரண்டுக்கும் மேற்பட்ட நிழல்-பதியம் குறும்பட பயிலரங்குகளில் படத்தொகுப்பு பயிற்றுவிப்பாளராகவும் காணொளி தொகுப்பாளராகவும் பணியாற்றினார்.",
                    p2: "பின்னர் அவர் <strong>சென்னை பிலிம் ஸ்கூலில் (2020–2021)</strong> மற்றும் <strong>நிழல் பதியம் திரைப்பட அகாடமியில் (2022–2023)</strong> இயக்கம் & திரைக்கதை எழுத்து விரிவுரையாளராக திரும்பினார், மேலும் <strong>7வது சென்னை சர்வதேச ஆவணப்பட மற்றும் குறும்பட விழாவின் (2019) நடுவர் குழுவில்</strong> பணியாற்றினார். இன்று, 2017 முதல் சுயாதீன தொகுப்பு மற்றும் திரைக்கதை எழுத்துடன், வளர்ந்து வரும் தொகுப்பாளர்களையும் எழுத்தாளர்களையும் தொடர்ந்து வழிநடத்தி வருகிறார்."
                }
            },

            timeline: {
                tag: "காலவரிசை பதிவு",
                title: "விரிவான வாழ்க்கை & பயண காலவரிசை",
                desc: "இடங்கள், பயிற்சி, வெளியீடுகள் மற்றும் கௌரவங்களின் முழுமையான காலவரிசைத் தோற்றம்."
            },

            timelineNodes: {
                node1: { title: "தமிழ் இலக்கியம் & கதைசொல்லலில் வேர்கள்", desc: "தமிழ்நாட்டில் வளர்ந்து, பாரம்பரிய புனைகதைகள், தமிழ் கவிதைகள் மற்றும் உள்ளூர் சினிமாவை ஆராய்வதில் ஆரம்பகால ஆர்வம் கொண்டவர்." },
                node2: { title: "எம்.ஜி.ஆர். திரைப்பட & தொலைக்காட்சி நிறுவன பயிற்சி", desc: "தமிழ்நாடு அரசு எம்.ஜி.ஆர். திரைப்பட & தொலைக்காட்சி நிறுவனத்தில் சேர்ந்தார். படத்தொகுப்பில் முதல் வகுப்பு பெருமையுடன் பட்டம் பெற்றார்." },
                node3: { title: "காணொளி தொகுப்பாளர் & உதவி இயக்குநர்", desc: "முதல் வகுப்பு பெருமையுடன் பட்டம் பெற்ற உடனேயே, சுயாதீன காணொளி தொகுப்பாளராகவும் உதவி இயக்குநராகவும் தொழில்முறை பணியைத் தொடங்கினார்." },
                node4: { title: "வீடியோ எடிட்டர், சத்தியம் தொலைக்காட்சி", desc: "சென்னையில் சத்தியம் மீடியா விஷன் பிரைவேட் லிமிடெட், சத்தியம் தொலைக்காட்சியில் காணொளி தொகுப்பாளராக பணியாற்றினார்." },
                node5: { title: "படத்தொகுப்பு பீடம் & 60+ குறும்படங்கள்", desc: "நிழல் பதியம் திரைப்பட அகாடமியில் படத்தொகுப்பு பீடமாகப் பணியாற்றி, சென்னை, புதுச்சேரி, கோயம்புத்தூர், சேலம், தேனி மற்றும் பவானி ஆகிய இடங்களில் நடந்த பயிலரங்குகளில் பயிற்றுவித்து, பழங்குடியினர் நலம் மற்றும் வேளாண்மைத் துறைகளுக்கான அரசு ஆவணப்படங்களைத் தொகுத்தார்." },
                node6: { title: "63வது தேசிய திரைப்பட விருது", desc: "ஜீவாவால் இறுதி தொகுப்பும் தலைப்பும் வடிவமைக்கப்பட்ட 'யாழ்ப்பாணம் தேட்சணாமூர்த்தி' ஆவணப்படம் 63வது தேசிய திரைப்பட விருதுகளில் சிறந்த கலை/பண்பாட்டு படமாக தேர்ந்தெடுக்கப்பட்டது." },
                node7: { title: "சுயாதீன தொகுப்பாளர், எழுத்தாளர் & எழுத்தாளர் சங்க உறுப்பினர்", desc: "சுயாதீன காணொளி தொகுப்பாளராகவும் திரைக்கதை எழுத்தாளராகவும் பணியைத் தொடங்கி, தென்னிந்திய திரைப்பட எழுத்தாளர் சங்கத்தின் இணை உறுப்பினராக (எண் 1663) ஆனார்." },
                node8: { title: "முதல் நூலும் ஆனந்த விகடன் கவிதையும்", desc: "'படத்தொகுப்பு: கலையும் அழகியலும்' (நிழல்-பதியம் பப்ளிகேஷன்ஸ்) நூலை வெளியிட்டு, 'அழைப்புகள்' கவிதை ஆனந்த விகடனில் வெளியானது." },
                node9: { title: "திரைப்பட விழா நடுவர் & நாடக விழா டிரெய்லர்", desc: "7வது சென்னை சர்வதேச ஆவணப்பட மற்றும் குறும்பட விழாவின் நடுவர் குழுவில் பங்கேற்று, தென்னிந்திய மக்கள் நாடக விழாவிற்கான விளம்பர டிரெய்லரை தொகுத்தார்." },
                node10: { title: "கவிதைத் தொகுப்பு & சென்னை பிலிம் ஸ்கூல்", desc: "'புதன் மழித்த மீசை' (முரண்கலரி பப்ளிகேஷன்ஸ்) கவிதைத் தொகுப்பை வெளியிட்டு, சென்னை பிலிம் ஸ்கூலில் இயக்கம் & திரைக்கதை எழுத்து விரிவுரையாளராக சேர்ந்தார்." },
                node11: { title: "சோறு, வெள்ளம் & இலக்கிய கௌரவங்கள்", desc: "'சோறு' (2021) மற்றும் 'வெள்ளம்' (2023) ஆவணப்படங்களை தொகுத்து, சென்னை புத்தக கண்காட்சிக்கான விளம்பர டிரெய்லரை தொகுத்து, தமிழ்நாடு முற்போக்கு எழுத்தாளர்கள் மற்றும் கலைஞர்கள் சங்கத்திடமிருந்து சிறுகதைக்கான பாராட்டுச் சான்றிதழ் பெற்றார்." },
                node12: { title: "வழிகாட்டுதல், திரைக்கதை எழுத்து & புதிய கையெழுத்துப் பிரதிகள்", desc: "நிழல் பதியம் திரைப்பட அகாடமியில் இயக்கம் & திரைக்கதை எழுத்து விரிவுரையாளராக தொடர்ந்து, சுயாதீன தொகுப்பு, இலக்கிய கட்டுரைகள் எழுதுதல் மற்றும் புதிய கையெழுத்துப் பிரதிகளை தயார் செய்தல்." }
            }
        },

        /* ---------- Home: recognition timeline ---------- */
        journey: {
            header: {
                tag: "மைல்கற்கள்",
                title: "அங்கீகாரம்",
                desc: "படைப்பாற்றல் வளர்ச்சி, வெளியீடுகள் மற்றும் சினிமா மைல்கற்களின் காட்சிப் பதிவு."
            },
            nodes: {
                node1: { year: "2009", title: "பட்டமும் முதல் எழுத்துகளும்", desc: "எம்.ஜி.ஆர். திரைப்பட & தொலைக்காட்சி நிறுவனத்தில் முதல் வகுப்பு பெருமையுடன் பட்டம் பெற்று, சுயாதீன தொகுப்பு பணியுடன் திரைப்பட கட்டுரைகள் எழுதத் தொடங்கினார்." },
                node2: { year: "2012", title: "நிழல் சினிமா இதழ் எழுத்தாளர்", desc: "'சிட்டி ஆஃப் காட்' கட்டுரையுடன் தொடங்கி, நிழல் சினிமா இதழில் நீண்டகால கட்டுரை வரிசையை எழுதி தமிழ் திரைப்பட விமர்சனத்தில் தனது குரலை உருவாக்கினார்." },
                node3: { year: "2016", title: "தேசிய திரைப்பட விருது", desc: "'யாழ்ப்பாணம் தேட்சணாமூர்த்தி' ஆவணப்படத்தை தொகுத்து, 63வது தேசிய திரைப்பட விருதுகளில் சிறந்த கலை/பண்பாட்டு படத்திற்கான விருதை பெற்றது." },
                node4: { year: "2018", title: "முதல் நூல் & எழுத்தாளர் சங்க உறுப்பினர்", desc: "'படத்தொகுப்பு: கலையும் அழகியலும்' — இந்தியாவின் முதல் தமிழ் படத்தொகுப்பு நூலை வெளியிட்டு, 'அழைப்புகள்' கவிதை ஆனந்த விகடனில் வெளியானது." },
                node5: { year: "2020", title: "கவிதைத் தொகுப்பு வெளியீடு", desc: "'புதன் மழித்த மீசை' தமிழ் கவிதைத் தொகுப்பை முரண்கலரி பப்ளிகேஷன்ஸ் மூலம் வெளியிட்டார்." },
                node6: { year: "2023", title: "ஆவணப்படங்களும் அங்கீகாரமும்", desc: "'சோறு', 'வெள்ளம்' ஆவணப்படங்களை தொகுத்து, சிறுகதைக்கான பாராட்டுச் சான்றிதழ் பெற்று, சென்னை சர்வதேச ஆவணப்பட விழாவின் நடுவர் குழுவில் பங்கேற்றார்." },
                node7: { year: "இன்று", title: "புதிய கதைகள் தொடர்கின்றன", desc: "சுயாதீன காணொளி தொகுப்பு மற்றும் திரைக்கதை எழுத்து, புதிய புனைகதை கையெழுத்துப் பிரதிகள், மற்றும் வரவிருக்கும் எழுத்தாளர்கள் மற்றும் தொகுப்பாளர்களுக்கு வழிகாட்டுதல்." }
            }
        },

        /* ---------- Category names + home "Explore my works" cards ----------
           categories.tabs is ALSO used by the works page tabs */
        categories: {
            header: {
                tag: "படைப்புகளை ஆராயுங்கள்",
                title: "படைப்புகளின் வகைகள்",
                desc: "படத்தொகுப்பு, எழுத்து, பயிற்றுவித்தல், புத்தகங்கள் மற்றும் சினிமா படைப்புகளைப் பல்வேறு வடிவங்களில் கண்டறியுங்கள்."
            },

            tabs: {
                viewAll: "அனைத்தையும் காண்க",
                editor: "படத்தொகுப்பாளர்",
                writer: "எழுத்தாளர்",
                tutor: "பயிற்றுநர்",
                scriptwriter: "திரைக்கதை எழுத்தாளர்",
                books: "புத்தகங்கள்",
                judge: "நடுவர்",
                shortFilms: "குறும்படம் / ஆவணப்படம்",
                poem: "கவிதை",
                article: "கட்டுரை"
            },

            editor: {
                title: "படத்தொகுப்பாளர்",
                desc: "திரைப்படங்கள், குறும்படங்கள் மற்றும் ஆவணப்படங்களுக்கான படத்தொகுப்புப் பணிகள்.",
                view: "படத்தொகுப்புப் பணிகளைக் காண →"
            },
            writer: {
                title: "எழுத்தாளர்",
                desc: "கட்டுரைகள் முதல் படைப்பிலக்கியம் வரை பல வடிவங்களில் எழுத்துப் பணிகள்.",
                view: "எழுத்துப் பணிகளைக் காண →"
            },
            tutor: {
                title: "பயிற்றுநர்",
                desc: "சினிமா, படத்தொகுப்பு, எழுத்து மற்றும் கதைசொல்லல் குறித்த சிறப்பு உரைகள் மற்றும் பயிலரங்குகள்.",
                view: "உரைகளைக் காண →"
            },
            scriptwriter: {
                title: "திரைக்கதை எழுத்தாளர்",
                desc: "திரைப்படங்களுக்கும் ஆவணப்படங்களுக்கும் உருவாக்கப்பட்ட திரைக்கதைகள்.",
                view: "திரைக்கதைகளைக் காண →"
            },
            books: {
                title: "புத்தகங்கள்",
                desc: "வெளியிடப்பட்ட தமிழ் நூல்கள்; வாசிக்கவும் விசாரிக்கவும்.",
                view: "புத்தகங்களைக் காண →"
            },
            judge: {
                title: "நடுவர்",
                desc: "திரைப்பட விழாக்கள் மற்றும் படைப்புப் போட்டிகளில் நடுவராகப் பங்கேற்பு.",
                view: "நடுவர் பணிகளைக் காண →"
            },
            shortFilms: {
                title: "குறும்படம் / ஆவணப்படம்",
                desc: "குறும்படங்கள் மற்றும் ஆவணப்படங்கள், அவற்றின் பங்களிப்பு விவரங்களுடன்.",
                view: "படங்களைக் காண →"
            },
            poem: {
                title: "கவிதை",
                desc: "சமகால தமிழ் கவிதைகளின் தொகுப்பு.",
                view: "கவிதைகளைக் காண →"
            },
            article: {
                title: "கட்டுரை",
                desc: "சினிமா கட்டுரைகள் மற்றும் ஊடகச் செய்திகள்.",
                view: "கட்டுரைகளைக் காண →"
            }
        },

        /* ---------- Home: achievements ---------- */
        achievements: {
            tag: "தாக்கம் & வீச்சு",
            title: "சாதனைகள் & அங்கீகாரம்",
            desc: "எழுத்து, தொகுப்பு மற்றும் வழிகாட்டுதலின் பல ஆண்டுகளின் முக்கிய சாதனைகள்.",

            publishedWorks: "வெளியிடப்பட்ட படைப்புகள்",
            yearsWriting: "எழுத்து ஆண்டுகள்",
            awardsHonors: "விருதுகள் & கௌரவங்கள்",
            readersStudents: "வாசகர்கள் & மாணவர்கள்"
        },

        /* ---------- Home: news ---------- */
        news: {
            tag: "செயல்பாட்டு பதிவு",
            title: "சமீபத்திய செய்திகள் & புதுப்பிப்புகள்",
            viewAll: "அனைத்து புதுப்பிப்புகளையும் காண →",

            article1: {
                tag: "புத்தக வெளியீடு",
                title: "புதிய பதிப்பு: படத்தொகுப்பு கைவினை",
                desc: "டிஜிட்டல் பணிப்பாய்வுகள் மற்றும் கதை தாளம் குறித்த புதுப்பிக்கப்பட்ட அத்தியாயங்களுடன் திருத்தப்பட்ட வெளியீடு.",
                date: "அக்டோபர் 2025"
            },
            article2: {
                tag: "இலக்கிய நிகழ்வு",
                title: "புத்தக விழாவில் முதன்மை பேச்சாளர்",
                desc: "வருடாந்திர இலக்கிய கண்காட்சியில் 'திரைக்கதை & எழுதப்பட்ட சொல்' குறித்து நுண்ணறிவு உரையாற்றினார்.",
                date: "ஜனவரி 2026"
            },
            article3: {
                tag: "நேர்காணல்",
                title: "உரையாடலில்: திரையும் பக்கமும்",
                desc: "படத்தொகுப்பு துல்லியத்திற்கும் புனைகதை எழுத்திற்கும் இடையிலான தொடர்பு குறித்த சிறப்பு நேர்காணல்.",
                date: "மார்ச் 2026"
            }
        },

        /* ---------- Home: contact call-to-action ---------- */
        contact: {
            tag: "தொடர்பு கொள்வோம்",
            title: "வெளியீட்டு வாய்ப்பு, பேச்சு அழைப்பு அல்லது ஒத்துழைப்பு மனதில் உள்ளதா?",
            desc: "புதிய கையெழுத்துப் பிரதிகள், திரைக்கதைகள், இலக்கிய பயிலரங்குகள் அல்லது பேச்சு நிகழ்ச்சிகள் குறித்து விவாதிக்க நான் எப்போதும் தயார்.",
            button: "ஜீவா பொன்னுச்சாமியை தொடர்பு கொள்ள →"
        },

        /* ---------- Home: testimonials (cards come from the database) ---------- */
        testimonials: {
            tag: "பரிந்துரைகள்",
            title: "வாசகர்கள் & கூட்டாளர்கள் கூறுவது",
            desc: "வெளியீட்டாளர்கள், வாசகர்கள் மற்றும் சக கதைசொல்லிகளின் கருத்துகள்.",
            viewDetails: "விவரங்களைக் காண்க →"
        },

        /* ---------- Footer ---------- */
        footer: {
            name: "ஜீவா பொன்னுச்சாமி",
            description: "தமிழ்நாட்டை சேர்ந்த எழுத்தாளர், கதைசொல்லி, திரைக்கதை ஆசிரியர் மற்றும் படத்தொகுப்பாளர்.",

            quickLinks: "விரைவு இணைப்புகள்",

            about: "எங்களை பற்றி",
            works: "படைப்புகள்",
            journey: "பயணம்",
            explore: "ஆராயுங்கள்",
            contact: "தொடர்பு",

            socialMedia: "சமூக ஊடகம்",
            getInTouch: "தொடர்பு கொள்ள",

            copyright: "© 2026 ஜீவா பொன்னுச்சாமி. அனைத்து உரிமைகளும் பாதுகாக்கப்பட்டவை.",
            crafted: "VIP25 IT Solutions உருவாக்கியது"
        },

        /* ---------- Gallery page (cards come from the database) ---------- */
        galleryPage: {
            hero: {
                tag: "காட்சி காப்பகங்கள்",
                title: "புகைப்படம் & காட்சி கதைகள்",
                subtitle: "ஃபிலிம், டிஜிட்டல், நிகழ்வுகள், பயணம் & தனிப்பட்ட படங்கள்",
                description:
                    "ஃபிலிம் புகைப்படங்கள், டிஜிட்டல் படைப்புகள், வெளியிடப்பட்ட பணிகள், பயிலரங்குகள், விருது விழாக்கள், நிகழ்வுகள், பயணங்கள் மற்றும் தனிப்பட்ட புகைப்படங்களின் தேர்ந்தெடுக்கப்பட்ட காட்சி காப்பகம்."
            },

            tabs: {
                filmBlackWhite: "கருப்பு & வெள்ளை ஃபிலிம்",
                filmColour: "வண்ண ஃபிலிம்",
                digital: "டிஜிட்டல்",
                published: "வெளியிடப்பட்டவை",
                filmWorkshop: "திரைப்பட பயிலரங்கு",
                awardCeremony: "விருது விழா",
                events: "நிகழ்வுகள்",
                travel: "பயணம்",
                personal: "தனிப்பட்டவை",
                viewAll: "அனைத்தையும் காண்க",
                viewLess: "குறைவாகக் காண்க"
            }
        },

        /* ---------- Article page ---------- */
        articlePage: {
            fullArticle: "முழு கட்டுரை",
            notFound: "கிடைக்கவில்லை",
            articleNotFound: "கட்டுரை கிடைக்கவில்லை",
            viewAllArticles: "அனைத்து கட்டுரைகளையும் காண →"
        },

        /* ---------- Works page: hero + static press cards ---------- */
        worksPage: {
            hero: {
                tag: "போர்ட்ஃபோலியோ தொகுப்பு",
                title: "புத்தகங்கள், நேர்காணல்கள், குறும்படங்கள் மற்றும் கட்டுரைகள்",
                subtitle: "படைப்புகள், நேர்காணல்கள், குறும்படங்கள் மற்றும் கட்டுரைகள்",
                description:
                    "வெளியிடப்பட்ட இலக்கியப் படைப்புகள், திரைப்படத் தொகுப்பு குறித்த நேர்காணல்கள், ஆவணப்படப் பணிகள், மாணவர் குறும்படத் தொகுப்புப் பணிகள் மற்றும் திரைப்படக் கட்டுரைகளைப் பார்வையிடுங்கள்."
            },

            cards: {
                press1: {
                    badge: "ஊடக செய்தி",
                    year: "இந்து தமிழ்",
                    title: "இந்து தமிழ் — இலக்கியம்",
                    description: "இந்து தமிழ் இலக்கியப் பகுதியில் வெளியான ஜீவா பொன்னுச்சாமியின் படைப்புகள் பற்றிய செய்தி/கட்டுரை.",
                    action: "கட்டுரையைப் படிக்க ↗"
                },
                press2: {
                    badge: "ஊடக செய்தி",
                    year: "இந்து தமிழ் · 2018",
                    title: "ஹிந்து டாக்கீஸ் — சினிமா",
                    description: "இந்து தமிழின் 'ஹிந்து டாக்கீஸ்' சினிமா இணைப்பிதழில் வெளியான செய்தி.",
                    action: "கட்டுரையைப் படிக்க ↗"
                },
                press3: {
                    badge: "ஊடக செய்தி",
                    year: "இந்து தமிழ்",
                    title: "இந்து தமிழ் — இலக்கியம்",
                    description: "இந்து தமிழ் இலக்கியப் பகுதியில் வெளியான ஜீவா பொன்னுச்சாமியின் படைப்புகள் பற்றிய செய்தி/கட்டுரை.",
                    action: "கட்டுரையைப் படிக்க ↗"
                },
                press4: {
                    badge: "ஊடக செய்தி",
                    year: "தினமணி · 2019",
                    title: "தினமணி — கவனியுங்கள்",
                    description: "தினமணி சென்னை பதிப்பின் ஜனவரி 2019 இதழில் வெளியான செய்தி.",
                    action: "கட்டுரையைப் படிக்க ↗"
                }
            }
        },

        /* ---------- Book details page ---------- */
        booksPage: {
            back: "← புத்தகங்களுக்குத் திரும்பு",
            badge: "புத்தகம்",
            enquire: "விசாரிக்க",
            about: "புத்தகத்தைப் பற்றி",
            enquiryTitle: "இந்த புத்தகம் பற்றி விசாரிக்க",
            send: "விசாரணையை அனுப்பு",
            notFound: "இந்த புத்தகம் கிடைக்கவில்லை."
        },

        /* ---------- Enquiry form (home modal + book page) ---------- */
        enquiry: {
            firstName: "முதல் பெயர் *",
            lastName: "கடைசி பெயர் *",
            phone: "தொலைபேசி எண் *",
            email: "மின்னஞ்சல் (விருப்பம்)",
            message: "செய்தி *",
            sending: "அனுப்புகிறது…",
            required: "முதல் பெயர், கடைசி பெயர், தொலைபேசி எண் மற்றும் செய்தியை நிரப்பவும்.",
            success: "நன்றி! உங்கள் விசாரணை பெறப்பட்டது. விரைவில் தொடர்பு கொள்வோம்.",
            fail: "விசாரணையை அனுப்ப இயலவில்லை. மீண்டும் முயற்சிக்கவும்."
        },

        /* ---------- Home contact modal heading ---------- */
        contactModal: {
            title: "ஜீவா பொன்னுச்சாமியைத் தொடர்பு கொள்ள",
            sub: "உங்கள் விசாரணையை அனுப்புங்கள், விரைவில் தொடர்பு கொள்வோம்.",
            send: "விசாரிக்க"
        },

        /* ---------- Small labels shared by works / books / home ---------- */
        common: {
            details: "விவரங்களைக் காண",
            openLink: "இணைப்பைத் திற →",
            by: "ஆசிரியர்:",
            empty: "இங்கு இன்னும் எதுவும் சேர்க்கப்படவில்லை.",
            viewMore: "மேலும் காண்க",
            viewLess: "குறைவாகக் காண்க",
            cinemaEssay: "சினிமா கட்டுரை",
            viewArticle: "கட்டுரையைக் காண"
        }
    }

};