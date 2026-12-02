

def helper_lcs(str1, str2, maxlen = None, curlen=0):
    #helper call
    #see how long the common substring is given two strings that start at the same letter
    #if they don't, cut down str2 until they start at the same
    
    
    #cut str2 until same start
    #find the common start
    #do it again until there is no str2
    #return max(Length, curlen), which is the substring that starts with str1[0]
    
    
    """take with grain of salt
    
    if str1[0] == str2[0]:
        curlen += 1
        return helper_lcs(str1[1:], str2[1:], cur)
    else: 
        if helper_lcs(str1, str2[1:]) > curlen:
            return 
        
    """
    
    pass



def longest_common_substring(str1, str2):
    
    #main call
    #use helper
    #cut str1 by length, recur
    
    """ take with grain of salt
    i=0
    j=0
    
    loop:
        compare str1[i] to str2[j]      #reiterate this comparison while there is still a str1[i] present in str2[j]
            true: 
                use helper
                each time helper finds a thing it updates curlen
                
                helper has to be called again to make sure it didn't find only the first occurence
            false:
                j = j+length
        
        update length
        i += length
        

    
    """
    
    pass



string1 = "abc"
string2 = "abd"


