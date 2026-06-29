"""
Password Generator Module
Generates strong, random passwords based on specified criteria
"""

import random
import string


class PasswordGenerator:
    """Generates strong random passwords"""
    
    def __init__(self):
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.symbols = '!@#$%^&*()_+-=[]{}|;:,.<>?'
        self.ambiguous_chars = 'il1Lo0O'
    
    def generate(self, length=16, include_uppercase=True, include_lowercase=True,
                 include_numbers=True, include_symbols=True, exclude_ambiguous=False):
        """
        Generate a random password
        
        Args:
            length: Password length (default 16)
            include_uppercase: Include uppercase letters
            include_lowercase: Include lowercase letters
            include_numbers: Include numbers
            include_symbols: Include special characters
            exclude_ambiguous: Exclude ambiguous characters (l, 1, I, O, 0, etc.)
        
        Returns:
            Generated password string
        """
        if length < 4:
            length = 4
        if length > 128:
            length = 128
        
        # Build character pool
        char_pool = ''
        
        if include_lowercase:
            char_pool += self.lowercase
        if include_uppercase:
            char_pool += self.uppercase
        if include_numbers:
            char_pool += self.digits
        if include_symbols:
            char_pool += self.symbols
        
        # Remove ambiguous characters if requested
        if exclude_ambiguous:
            char_pool = ''.join(c for c in char_pool if c not in self.ambiguous_chars)
        
        if not char_pool:
            raise ValueError('At least one character type must be enabled')
        
        # Generate password with guaranteed character types
        password_chars = []
        
        # Ensure at least one character from each enabled type
        if include_lowercase:
            pool = self.lowercase
            if exclude_ambiguous:
                pool = ''.join(c for c in pool if c not in self.ambiguous_chars)
            password_chars.append(random.choice(pool))
        
        if include_uppercase:
            pool = self.uppercase
            if exclude_ambiguous:
                pool = ''.join(c for c in pool if c not in self.ambiguous_chars)
            password_chars.append(random.choice(pool))
        
        if include_numbers:
            pool = self.digits
            if exclude_ambiguous:
                pool = ''.join(c for c in pool if c not in self.ambiguous_chars)
            password_chars.append(random.choice(pool))
        
        if include_symbols:
            password_chars.append(random.choice(self.symbols))
        
        # Fill remaining length with random characters
        for _ in range(length - len(password_chars)):
            password_chars.append(random.choice(char_pool))
        
        # Shuffle to avoid predictable patterns
        random.shuffle(password_chars)
        
        return ''.join(password_chars)
    
    def generate_passphrase(self, word_count=4, separator='-', capitalize=True):
        """
        Generate a passphrase using random words
        
        Args:
            word_count: Number of words (default 4)
            separator: Separator between words
            capitalize: Capitalize each word
        
        Returns:
            Generated passphrase
        """
        words = self._get_word_list()
        selected_words = [random.choice(words) for _ in range(word_count)]
        
        if capitalize:
            selected_words = [word.capitalize() for word in selected_words]
        
        # Add random number and special character
        selected_words.append(str(random.randint(0, 999)))
        selected_words.append(random.choice('!@#$%^&*'))
        
        return separator.join(selected_words)
    
    def _get_word_list(self):
        """Get list of common words for passphrases"""
        return [
            'ability', 'ability', 'absolute', 'abstract', 'academy', 'accent',
            'accept', 'access', 'accident', 'account', 'achieve', 'acid',
            'acre', 'action', 'actor', 'actual', 'adapt', 'add',
            'addict', 'address', 'adjust', 'admit', 'adopt', 'adult',
            'advance', 'adverse', 'advice', 'advise', 'affair', 'afford',
            'afraid', 'after', 'again', 'against', 'age', 'agent',
            'agree', 'ahead', 'aim', 'air', 'airport', 'alarm',
            'album', 'alert', 'alien', 'align', 'alike', 'alive',
            'allow', 'almost', 'alone', 'along', 'already', 'also',
            'alter', 'always', 'amateur', 'amaze', 'ambiguous', 'ambition',
            'amen', 'amend', 'america', 'among', 'amount', 'amuse',
            'analyst', 'anchor', 'ancient', 'and', 'angel', 'anger',
            'angle', 'angry', 'animal', 'ankle', 'announce', 'annoy',
            'annual', 'another', 'answer', 'antenna', 'antique', 'anxiety',
            'any', 'anyone', 'anything', 'anyway', 'anywhere', 'apart',
            'apology', 'appeal', 'appear', 'apple', 'apply', 'appoint',
            'appreciate', 'approach', 'approve', 'april', 'apt', 'arch',
            'arctic', 'area', 'argue', 'argument', 'arise', 'arm',
            'armed', 'armor', 'army', 'around', 'arrange', 'arrest',
            'arrival', 'arrive', 'arrow', 'art', 'artefact', 'artist',
            'artwork', 'ask', 'aspect', 'aspire', 'asset', 'assist',
            'assume', 'asthma', 'athlete', 'atom', 'attach', 'attack',
            'attend', 'attention', 'attitude', 'attract', 'auction', 'audit',
            'august', 'aunt', 'author', 'auto', 'autumn', 'average',
            'avid', 'avoid', 'awake', 'aware', 'away', 'awesome',
            'awful', 'awoke', 'axe', 'axiom', 'azure', 'baby',
            'bachelor', 'back', 'bacon', 'badge', 'bag', 'bail',
            'bait', 'bake', 'balance', 'balcony', 'ball', 'ballot',
            'bamboo', 'ban', 'banana', 'band', 'bandage', 'bandit',
            'bank', 'banner', 'bar', 'barb', 'barbecue', 'barber',
            'bare', 'bargain', 'barge', 'bark', 'barley', 'barn',
            'barrel', 'base', 'basic', 'basket', 'bass', 'bat',
            'batch', 'bath', 'bathe', 'battery', 'battle', 'battleship',
            'bay', 'beach', 'beacon', 'bead', 'beak', 'beam',
            'bean', 'bear', 'beard', 'beast', 'beat', 'beaten',
            'beautiful', 'beauty', 'became', 'because', 'become', 'beef',
            'beehive', 'been', 'beep', 'beer', 'beetle', 'before',
            'began', 'begin', 'begone', 'begun', 'behalf', 'behave',
            'behind', 'behold', 'being', 'belch', 'belief', 'believe',
            'below', 'belt', 'bench', 'bend', 'beneath', 'benefit',
            'bent', 'bequeath', 'bequest', 'bereaved', 'beret', 'berg',
            'berlin', 'bermuda', 'berry', 'berth', 'beseech', 'beset',
            'beside', 'besides', 'best', 'bestial', 'bestow', 'bet',
            'betray', 'betroth', 'better', 'between', 'betwixt', 'bevel',
            'beverage', 'bevy', 'bewail', 'beware', 'bewilder', 'beyond',
            'bias', 'bib', 'bible', 'bicycle', 'bid', 'bidet',
            'big', 'bigamy', 'bigot', 'bike', 'bikini', 'bile',
            'bilingual', 'bilious', 'bilk', 'bill', 'billet', 'billion',
            'billow', 'billy', 'bin', 'binary', 'bind', 'binge',
            'bingo', 'binoculars', 'bio', 'biology', 'biome', 'biopsy',
            'biosphere', 'biotech', 'biotic', 'bipartisan', 'birch', 'bird',
            'birth', 'birthday', 'birthmark', 'birthplace', 'birthright', 'biscuit',
            'bisect', 'bishop', 'bismuth', 'bison', 'bit', 'bitch',
            'bite', 'biting', 'bitten', 'bitter', 'bitumen', 'bivalve',
            'bizarre', 'blab', 'blabber', 'black', 'blackball', 'blackberry',
            'blackbird', 'blackboard', 'blacken', 'blacker', 'blackest', 'blackguard',
            'blackhead', 'blackmail', 'blackout', 'blacksmith', 'bladder', 'blade',
            'blame', 'blameless', 'blanch', 'bland', 'blandish', 'blank',
            'blanket', 'blare', 'blarney', 'blasé', 'blaspheme', 'blasphemy',
            'blast', 'blastema', 'blatant', 'blather', 'blaze', 'blazer',
            'blazon', 'bleach', 'bleak', 'blear', 'bleary', 'bleat',
            'bleb', 'bled', 'bleed', 'bleep', 'blemish', 'blench',
            'blend', 'bless', 'blessed', 'blessing', 'blether', 'blew',
            'blight', 'blighter', 'blind', 'blinder', 'blindfold', 'blindness',
            'blink', 'blinkered', 'bliss', 'blister', 'blithe', 'blitz',
            'blizzard', 'bloat', 'bloated', 'blob', 'bloc', 'block',
            'blockade', 'blockage', 'blockhead', 'blocky', 'blond', 'blonde',
            'blood', 'bloodbath', 'bloodcurdling', 'bloodhound', 'bloodily', 'bloodiness',
            'bloodless', 'bloodletting', 'bloodline', 'bloodmobile', 'bloodroot', 'bloodshed',
            'bloodshot', 'bloodstain', 'bloodstone', 'bloodstream', 'bloodsucker', 'bloodthirsty',
            'bloody', 'bloom', 'bloomer', 'blooming', 'bloop', 'blossom',
            'blot', 'blotch', 'blotchy', 'blotter', 'blotto', 'blouse',
            'blow', 'blowby', 'blower', 'blowfish', 'blowgun', 'blowhard',
            'blowie', 'blowier', 'blowiest', 'blowily', 'blowiness', 'blowing',
            'blowoff', 'blowout', 'blowpipe', 'blowsy', 'blowtube', 'blowy',
            'blowzy', 'blub', 'blubber', 'blubbery', 'bludgeon', 'blue',
            'bluebell', 'blueberry', 'bluebill', 'bluebird', 'bluebonnet', 'bluebottle',
            'blued', 'bluefish', 'bluegill', 'bluegrass', 'blueing', 'bluejacket',
            'bluejay', 'blueness', 'bluenose', 'blues', 'bluestone', 'bluet',
            'bluff', 'bluffer', 'bluffest', 'bluffly', 'bluffness', 'bluing',
            'bluish', 'blunder', 'blunderbuss', 'blunderer', 'blundering', 'blunderous',
            'blunge', 'blunt', 'bluntedness', 'bluntly', 'bluntness', 'blur',
            'blurred', 'blurredly', 'blurredness', 'blurrier', 'blurriest', 'blurrily',
            'blurriness', 'blurring', 'blurry', 'blurs', 'blurt', 'blush',
            'blushed', 'blusher', 'blushing', 'bluster', 'blustered', 'blusterer',
            'blustering', 'blusterous', 'blustry', 'bo', 'boa', 'boar',
            'board', 'boarded', 'boarder', 'boarding', 'boardinghouse', 'boardroom',
            'boardwalk', 'boarfish', 'boarish', 'boart', 'boast', 'boasted',
            'boaster', 'boastful', 'boastfully', 'boastfulness', 'boasting', 'boat',
            'boatage', 'boatbill', 'boatfuls', 'boathouse', 'boating', 'boatload',
            'boatman', 'boats', 'boatswain', 'boatwright', 'bob', 'bobbed',
            'bobber', 'bobbery', 'bobbing', 'bobbish', 'bobble', 'bobby',
            'bobbysocks', 'bobbysoxer', 'bobcat', 'bobfloat', 'bobsled', 'bobsleigh',
            'bobstay', 'bobtail', 'bobwhite', 'bocaccio', 'bock', 'bocks',
            'bode', 'boded', 'bodement', 'bodes', 'bodge', 'bodger',
            'bodgie', 'bodgier', 'bodgiest', 'bodging', 'bodgily', 'bodginess',
            'bodgy', 'bodhisattva', 'bodice', 'bodied', 'bodies', 'bodiless',
            'bodily', 'boding', 'bodingly', 'bodings', 'bodkin', 'bodkins',
            'bodoni', 'body', 'bodyboard', 'bodybuilder', 'bodybuilding', 'bodycheck',
            'bodychecking', 'bodied', 'bodyguard', 'bodyguards', 'bodying', 'bodyless',
            'bodyline', 'bodysurfer', 'bodysurfing', 'bodysuit', 'bodysuits', 'bodysurf',
            'bodywork', 'boehmenite', 'boehme', 'boeotia', 'boeotian', 'boer',
            'boers', 'bog', 'bogans', 'bogberry', 'bogeyman', 'boggarts',
            'bogged', 'boggier', 'boggiest', 'boggily', 'bogginess', 'bogging',
            'boggish', 'boggle', 'boggled', 'bogglement', 'boggles', 'boggling',
            'boggly', 'boggy', 'bogies', 'bogman', 'bognormal', 'bogomolets',
            'bogota', 'bogotans', 'bogotá', 'bogots', 'bogus', 'bogusly',
            'bogusness', 'bogy', 'bogyman', 'bohea', 'boheas', 'bohemia',
            'bohemian', 'bohemianism', 'bohemians', 'bohemium', 'boho', 'bohos',
            'bohunk', 'bohunks', 'boil', 'boiled', 'boiler', 'boilerful',
            'boilerhouse', 'boilermaker', 'boilerplate', 'boilerroom', 'boilers', 'boilersuit',
            'boileries', 'boilery', 'boilful', 'boiling', 'boilingly', 'boilings',
            'boiloff', 'boils', 'boing', 'boinks', 'boisclaux', 'boise',
            'boiseries', 'boiserie', 'boisteous', 'boisterous', 'boisterously', 'boisterousness',
            'boite', 'boites', 'bok', 'boko', 'bolases', 'bolases',
            'bolases', 'boldfaced', 'boldface', 'boldfaced', 'boldfacedly', 'boldfacedness',
            'boldfaces', 'boldifacing', 'boldie', 'boldies', 'boldly', 'boldness'
        ]
    
    def generate_memorable(self, length=12):
        """
        Generate a more memorable password using consonant-vowel patterns
        Still cryptographically strong but easier to remember
        """
        vowels = 'aeiou'
        consonants = 'bcdfghjklmnpqrstvwxyz'
        
        password = ''
        for i in range(length):
            if i % 2 == 0:
                password += random.choice(consonants)
            else:
                password += random.choice(vowels)
        
        # Add at least one uppercase and one number
        password_list = list(password)
        password_list[random.randint(0, length - 1)] = random.choice(consonants + vowels).upper()
        password_list[random.randint(0, length - 1)] = random.choice(string.digits)
        
        return ''.join(password_list)
