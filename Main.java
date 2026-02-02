import java.util.*;
class TrieNode{
    HashMap<Character,TrieNode> c=new HashMap<>();
    boolean end;
}
class Trie{
    TrieNode r=new TrieNode();
    void insert(String w){
        TrieNode cur=r;
        for(char ch:w.toCharArray()){
            cur.c.putIfAbsent(ch,new TrieNode());
            cur=cur.c.get(ch);}
        cur.end=true;}
    boolean search(String w){
        TrieNode cur=r;
        for(char ch:w.toCharArray()){
            if(!cur.c.containsKey(ch)) return false;
            cur=cur.c.get(ch);}
        return cur.end;}
    boolean startsWith(String p){
        TrieNode cur=r;
        for(char ch:p.toCharArray()){
            if(!cur.c.containsKey(ch)) return false;
            cur=cur.c.get(ch);}
        return true;}}
public class Main{
    static void run(String title,String[] data,String w1,String w2,String p1,String p2){
        Trie t=new Trie();
        for(String s:data) t.insert(s);
        System.out.println(title);
        System.out.println(t.search(w1));
        System.out.println(t.search(w2));
        System.out.println(t.startsWith(p1));
        System.out.println(t.startsWith(p2));
        System.out.println();}
    public static void main(String[] args){
        run("Students",
            new String[]{"Ravi","Ramesh","Raj","Rahul","Rekha"},
            "Ravi","Rohan","Ra","Re");
        run("Keywords",
            new String[]{"mobile","mouse","moneypot","monitor","mousepad"},
            "mouse","monkey","mon","mou");
        run("Cities",
            new String[]{"Delhi","Dehradun","Dharwad","Mumbai","Mysore"},
            "Delhi","Dublin","Dh","My");
        run("Contacts",
            new String[]{"Anil","Anitha","Anirudh","Bala","Balaji"},
            "Anil","Anand","Ani","Bal");
        run("Courses",
            new String[]{"CS101","CS102","CS201","EE101","ME105"},
            "CS101","CS301","CS","EE");
        run("Dictionary",
            new String[]{"cat","can","candle","dog","doll","dorm"},
            "cat","cab","can","do");
        run("Countries",
            new String[]{"India","Indonesia","Iran","Italy","Iceland"},
            "India","Ireland","Ind","Ic");
        run("Books",
            new String[]{"Data","Database","DataScience","Design","Development"},
            "Data","DataMining","Data","Dev");
    }
}
