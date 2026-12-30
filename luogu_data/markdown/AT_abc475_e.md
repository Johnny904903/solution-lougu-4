# AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 难度：提高+/省选−（difficulty=4）
- 标签：字典树 Trie, bitset
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc475_e

## 题目描述

一个智力竞赛正在举行。这里有 $N$ 个选手，编号从 $1$ 到 $N$，他们中至多 $M$ 个可以获胜。

这个智力竞赛由 $K$ 个判断题组成，这个判断题的答案是 `o` 或 `x`。

第 $i$ 个选手对第 $j$ 个问题的答案是字符串 $S_i$ 的第 $j$ 个字符。第 $j$ 个问题的正确答案是字符串 $T$ 的第 $j$ 个字符。

获胜者由下面的流程选出：

+ 一开始，获胜者和出局者的数量都是 $0$。所有的 $N$ 个选手都是待定者。

+ 对于每个 $k=1,2,\cdots,K$，依次执行下面的流程。

  + 如果当前的待定者中答对第 $k$ 个问题的人数加上获胜者的人数不超过 $M$，这些答对的人立即成为获胜者，不再是待定者。
 
  + 否则答错这个问题的待定者立即出局，不再是待定者。
 
+ 最后，处理完所有题目后，如果还有人待定，这些待定者出局。

给出 $Q$ 个询问，形式如下。按顺序回答他们。

+ 给出整数 $i,j$，改变第 $i$ 个选手对第 $j$ 个问题的答案（从 `o` 变为 `x`，或者 `x` 变为 `o`）。然后输出第 $i$ 个选手是否最后为获胜者。

修改永久保留，会影响后面的所有询问。

## 输入格式

第一行三个整数 $N,M,K$。

接下来一行一个字符串 $T$。

接下来 $N$ 行每行一个字符串，表示 $S_1,S_2,\cdots,S_N$。

接下来一行一个整数 $Q$ 表示询问个数。

接下来 $Q$ 行，每行两个整数 $i,j$，具体意义见题目描述。

## 输出格式

输出 $Q$ 行，如果第 $q$ 个问题问的人能获胜，在第 $q$ 行输出 `Yes`。否则输出 `No`。

## 样例

### 样例输入 #1

```text
5 3 3
oxo
oxo
oxx
xxo
xox
xoo
3
5 1
1 3
4 1
```

### 样例输出 #1

```text
Yes
Yes
No
```

### 样例输入 #2

```text
3 1 2
ox
xo
oo
ox
4
3 1
1 1
2 2
1 2
```

### 样例输出 #2

```text
No
No
Yes
No
```

### 样例输入 #3

```text
1 1 1
o
o
2
1 1
1 1
```

### 样例输出 #3

```text
No
Yes
```

## 提示

+ 在第一个询问之前，选手 $1,2$ 在问题 $1$ 上获胜且选手 $3$ 在问题 $2$ 上获胜，因此获胜者是 $1,2,3$。

+ 在第一次修改后，选手 $1,2,5$ 在问题 $1$ 上获胜，其中 $5$ 为询问对象，因此输出 `Yes`。

+ 在第二次修改后，依旧是选手 $1,2,5$ 在问题 $1$ 上获胜，其中 $1$ 为询问对象，因此输出 `Yes`。

+ 在第三次修改后，在第一个问题上选手 $3$ 出局，选手 $1,2$ 在第二个问题上获胜，选手 $5$ 在第三个问题上获胜。而最后 $4$ 没有获胜，所以输出 `No`。

### 数据范围

- $ 1 \leq M \leq N \leq 3\times 10^4 $。
- $ 1 \leq K \leq 200 $。
- $ S_i $  和  $ T $  都是长  $ K $  的字符串，由 `o` 和 `x` 组成。
- $ 1 \leq Q \leq 5\times 10^4 $。
- 对于每个询问 $ 1\leq i \leq N $  且  $ 1 \leq j \leq K $。

## 题解（共 25 篇，已抓取 25 篇）

### 题解 1：AT_abc475_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-09-13 10:45
- 点赞：51
- 原文链接：https://www.luogu.com.cn/article/rtarc5w7

很好的题！

感觉这场比较两极分化，过了 E 的都没过 F，过了 F 的都没过 E，E F 都过可以进前三百，太可怕了！

个人认为 E 比 F 要难一些，这个从本人的耗时也能看出来一点，E 我用了将近一个小时，而 F 只用了不到半小时。

---

本题解较长，希望你能耐心看完喵 /xin。

如果你直接对着题目的这个说法去想，你就会发现你的大脑成功爆炸了。为啥呢，主要是因为你需要处理已经被淘汰或已经被录取的人的数量删除，然后你每次还得查询，还得通过一批人，虽然均摊是 $O(n)$ 的，但总的下来 $O(Qn)$ 无法接受。没法快速想到什么很好的办法解决这里的问题，那咋办？

继续分析每次录取和淘汰的一类人。每次要么是录取答对了这题的人，要么是淘汰答错了这题的人，那么还未被确定的人就是另外一类。那么当枚举到第 $k$ 题的回答情况时，目前还未确定录取或淘汰的人，在前 $k-1$ 的答题情况一定是一样的一段前缀！比如，在考虑 $i < k$ 的题目时，录取了答对 $i$ 的人，那么当前还未确定的人在第 $i$ 题一定答错了；如果是淘汰了答错 $i$ 的人，那么当前还未确定的人在第 $i$ 题一定答对了。

这是一个非常非常好的性质！那么就可以去考虑维护以当前要求前缀为前缀的人数。想到前缀你会想到什么？对，字典树！如果你不会字典树，[出门左转学一下再说](https://www.luogu.com.cn/article/ba4cocrb)。我们把每个人的情况扔进字典树里塞着，就可以快速解决这个问题了。当然，这个字典树只有 $0$ 和 $1$，也就是答错和答对两种节点。

实时维护一个 $now$，也就是当前还未确定的人的前缀字典树中位置。最开始这个 $now$ 是根节点，我一般用 $0$。每次我们考虑到这个 $k$ 这道题，我们就先判断 $now$ 往 $1$ 的边，也就是答对的那条边走，如果人数不超过当前 $m$，就录取这些 $1$ 的人，然后减少 $m$ 的值，**并让 $now$ 的真实值往 $0$ 的边，也就是答错的那条边走**，因为这个走法才是还未确定的人。否则呢，我们就淘汰掉答错的那些人，**然后让 $now$ 的真实值往 $1$ 的边，也就是答对的那条边走**。

上面的步骤是核心，大家应该能够理解我的描述吧？嗯，这个地方搞定之后整个题目基本就结束了。——等一下等一下，题目要我们求的是第 $i$ 个人到底有没有被录取啊，在这个过程中，如何判断第 $i$ 个人的通过情况呢？很简单，如果某一次录取了答对第 $k$ 题的人，就判断一下第 $i$ 个人有没有答对这题，如果答对了直接录取并打破循环；如果某一次淘汰了答错第 $k$ 题的人，就判断一下第 $i$ 个人有没有答错这题，如果答错了就淘汰掉并打破循环。如果循环走到了最后还没确定第 $i$ 个人，那么也是被淘汰了。

感觉我讲的特别复杂，但是整个逻辑就是这样的，应该还算好理解吧……最后要处理的就是每次的修改了，这个简单，我们直接删去原值，然后修改后加上原值就行，更新字典树。字典树的删除和增加大家应该都会，我就不多叙述了喵。

呜，一下子就写了这么多。不过到这里大家应该都明白最终的做法了吧？如果有不懂的地方欢迎评论区留言提问喵，我会尽快私信回复的！

::::success[code && [submission](https://atcoder.jp/contests/abc475/submissions/79220042)]
```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
#define _i128 __int128
using namespace std;
const int N = 3e4+5;
const int N2 = 1e7+5;
int n,M,K,Q;
char c[N][205];
int t[N2][2],cnt[N2],Cnt;
string T;
int read(){
    int su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
void Add(char p[205]){
    int now=0;
    for(int i=1;i<=K;i++){
        int x=(p[i]=='o'?1:0);
        if(!t[now][x])t[now][x]=++Cnt;//开新点
        now=t[now][x];
        cnt[now]++;//经过
    }return;//加点成功
}
void Del(char p[205]){
    int now=0;
    for(int i=1;i<=K;i++){
        int x=(p[i]=='o'?1:0);
        now=t[now][x],cnt[now]--;//删去痕迹
    }return;//删点成功
}
int main(){
    n=read(),M=read(),K=read();
    cin>>T;T=" "+T;
    for(int i=1;i<=n;i++)
        for(int j=1;j<=K;j++){
            cin>>c[i][j];
            if(c[i][j]==T[j])c[i][j]='o';
            else c[i][j]='x';
        }
    for(int i=1;i<=n;i++)Add(c[i]);//初始化
    Q=read();
    while(Q--){
        int iii=read(),jjj=read();
        Del(c[iii]);//删除原值
        c[iii][jjj]=(c[iii][jjj]=='o'?'x':'o');//取反
        Add(c[iii]);//增加新值
        int m=M;//当前剩余数量
        int now=0;//当前字典序走到哪一步
        int Ans=0;//1 表示录取 0 表示淘汰
        for(int i=1;i<=K;i++){
            if(Ans)break;//胜负已定 你别跑了
            int ok=t[now][1];
            int no=t[now][0];
            if(ok&&cnt[ok]){
                //有这个点，并且这个点里边有人
                if(cnt[ok]<=m){
                    //为 1 的录取
                    if(c[iii][i]=='o'){Ans=1;break;}
                    m-=cnt[ok];//少掉这些
                    now=no;//往还没被决策的方向走
                }
                else{
                    if(c[iii][i]=='x'){Ans=-1;break;}
                    now=ok;//往对的方向走
                }
            }
            else{
                //只能往错的方向走了
                if(!no||!cnt[no])break;//没人了 那跑路吧
                now=no;//更新
            }
        }
        if(Ans==1)cout<<"Yes\n";
        else cout<<"No\n";
    }
    return 0;
}
```
::::

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：miyachn（UID 1295276）
- 发布时间：2026-09-13 19:47
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/qqdez2fs

将每个选手的答案和正确答案比较，得到一个新的 `01` 串，其中 `1` 表示答对，`0` 表示答错。

假设当前已有 $p$ 人确定晋级，未确定的人中这一题有 $d$ 人答对：

- 如果 $$p+d\le M$$：答对的人全部晋级，剩下未确定的人一定都答错，所以继续只看 `0`；
- 如果 $$p+d\gt M$$：答错的人全部淘汰，剩下未确定的人一定都答对，所以继续只看 `1`。

不难看出只要知道当前未确定选手中下一题有多少人答对就能决定下一步走 `0` 还是 `1`。可以把所有选手的 `01` 串插入一棵 Trie，每个节点维护分别维护 `0` 儿子， `1` 儿子以及经过该节点的选手数量。直接修改结点太麻烦了，我们可以改为把旧版本结点删掉再加入新版本节点。有了这些接下来模拟即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=(30009+50009)*209+9;
int n,m,k,q,tot=1;
char t[209],ok[30009][209];
int c0[N],c1[N],cn[N];
void ins(int x,int d){
    int u=1;
    cn[u]+=d;
    for(int j=1;j<=k;j++){
        int b=ok[x][j]-'0';
        if(b==0){
            if(!c0[u]){
                c0[u]=++tot;
                c0[tot]=c1[tot]=cn[tot]=0;
            }
            u=c0[u];
        }
        else{
            if(!c1[u]){
                c1[u]=++tot;
                c0[tot]=c1[tot]=cn[tot]=0;
            }
            u=c1[u];
        }
        cn[u]+=d;
    }
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin>>n>>m>>k>>t;
    for(int i=1;i<=n;i++){
        char s[205];
        cin>>s;
        for(int j=1;j<=k;j++)
            ok[i][j]=(s[j-1]==t[j-1])?'1':'0';
    }
    c0[1]=c1[1]=cn[1]=0;
    for(int i=1;i<=n;i++) ins(i,1);
    cin>>q;
    while(q--){
        int i,j;
        cin>>i>>j;
        ins(i,-1);//路径上的人数减一，相当于删除
        ok[i][j]^=1;
        ins(i,1);//路径上的人数加一，相当于插入
        int u=1,p=0;
        bool a=1,f=0;
        //a表示这个选手目前是否被确定，f表示如果确定了是晋级还是淘汰
        for(int x=1;x<=k&&u;x++){
            int b=ok[i][x]-'0';
            int d=c1[u]?cn[c1[u]]:0;
            if(p+d<=m){
                p+=d;
                if(a&&b){
                    f=1;a=0;
                }
                u=c0[u];
            }
            else{
                if(a&&!b) a=0;
                u=c1[u];
            }
        }
        if(f) cout<<"Yes"<<endl;
        else cout<<"No"<<endl;
    }
    return 0;
}
```

---

### 题解 3：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：RainSea（UID 1542698）
- 发布时间：2026-09-13 14:55
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/32blgcyr

:::info[一些废话]
比较考验观察力的题。
>@[Moya_Rao](https://www.luogu.com.cn/user/814130) 老师的[题解](https://www.luogu.com.cn/article/rtarc5w7)宣称：
 > > 感觉这场比较两极分化，过了 E 的都没过 F，过了 F 的都没过 E，E F 都过可以进前三百，太可怕了！
>  
> 这是真的，E 475(1) F 525(1)，结算 rk207 Rating 1505->1603。
>
>~~她的讲的比我好很多啊。/ll~~
:::
:::info[题意]
$N$ 名选手，最多 $M$ 人通过。$K$ 道判断题，正确答案为 $T$。

按题号 $1 \rightarrow K$ 依次判定：

设当前已通过人数为 $c$，未确定者中第 $k$ 题答对的有 $x$ 人，若 $c + x \le M$，这 $x$ 人全部通过，否则未确定者中第 $k$ 题答错的全部淘汰。

最后未确定者全淘汰。每次查询翻转某选手某题的答案，问该选手是否通过。
:::
先把每个选手的答题情况转为 01 串。

观察可以发现，前缀相同的选手命运是相同的。

因为判定只看前缀相同的群体中第 $k$ 题答对的人数。所以可以把每个选手的答题情况插入 Trie 中。

然后考虑怎么回答每个询问。

沿选手 $i$ 的 Trie 路径走，维护一个 $q$ 表示已经确定通过的人数。

设当前走到节点 $p$，记 $\text{cnt}^{'} = \text{cnt}_{ch_{p,1}}$，即当前前缀下第 $j$ 题答对人数。

对 $q+\text{cnt}^{'}$ 的情况分讨：

 - 小于等于 $M$，这 $\text{cnt}^{'}$ 人通过。

   -  若 $i$ 答对，则 $i$ 通过，返回 ```Yes```。
   -  若 $i$ 答错，则 $p \leftarrow ch_{p,0}$，$q$ 加上 $\text{cnt}^{'}$ 并继续。

 - 大于 $M$ 的话，答错者淘汰。

   - 若 $i$ 答错，$i$ 淘汰，返回 ```No```。
   - 若 $i$ 答对：$p \leftarrow ch_{p,1}$，继续。

走完仍未通过则返回 ```No```。

这题就做完了，时间复杂度应为 $\Omicron((N+Q)K)$。
:::info[代码]
```cpp
#include<bits/stdc++.h>
#define BUF 1<<20
#define IL inline
#define ll long long
#define ri register int
#define F(i,a,b) for(ri i=a;i<=b;i++)
#define FF(i,a,b) for(ri i=b;i>=a;i--)
#define u64 uint64_t
#define ull unsigned long long
#define i128 __int128
#define vec vector
#define vi vector<int>
#define vll vector<ll>
#define vb vector<bool>
#define prq priority_queue
#define pii pair<int,int>
#define pill pair<int,ll>
#define plli pair<ll,int>
#define um unordered_map
#define mii map<int,int>
#define us unordered_set
#define pb(x) push_back(x)
#define fi first
#define se second
#define fr() front()
#define bk() back()
#define beg() begin()
#define Fill(a,b) memset(a,b,sizeof(a))
#define space putchar(' ')
#define Endl putchar('\n')
using namespace std;
const int N=3e4+5,K=205,M=7e6+5;
const ll inf=0x3f3f3f3f3f3f3f3fLL;
const double eps=1e-9;
char buf[BUF],*p1=buf,*p2=buf;
#define getchar_unlocked()((p1==p2)&&(p2=(p1=buf)+fread(buf,1,BUF,stdin),p1==p2)?EOF:*p1++)
int n,m,k,q;
char s[N][K],t[K];
int v[N][K];
struct Trie{
	int ch[M][2],idx=0,cnt[M];
	IL void insert(int*v){
    	int p=0;
    	cnt[p]++;
    	F(j,0,k-1){
        	int b=v[j];
        	if(!ch[p][b]){
            	ch[p][b]=++idx;
            	ch[idx][0]=ch[idx][1]=0;
            	cnt[idx]=0;
        	}
        	p=ch[p][b];
        	cnt[p]++;
    	}
	}
	IL void remove(int*v){
    	int p=0;
    	cnt[p]--;
    	F(j,0,k-1){
        	int b=v[j];
        	p=ch[p][b];
        	cnt[p]--;
    	}
	}
	IL int check(int i){
    	int p=0,q4=0;
    	F(j,0,k-1){
        	int b=v[i][j];
        	int v1=ch[p][1],v0=ch[p][0];
        	int cnt1=(v1!=0)?cnt[v1]:0;
        	if(q4+cnt1<=m){
            	if(b==1) return 1;
				else{
                	p=v0;
                	q4+=cnt1;
            	}
        	}
			else{
            	if(b==0) return 0;
				else p=v1;
        	}
    	}
    	return 0;
	}
} trie;
IL int read(){
	int k=0,f=1;
	char c=getchar_unlocked();
	while(c<'0'||c>'9'){
		if(c=='-') f=-1;
		c=getchar_unlocked();
	}
	while(c>='0'&&c<='9') k=k*10+c-'0',c=getchar_unlocked();
	return k*f;
}
IL void write(int x){
	if(x<0) putchar('-'),x=-x;
	if(x<10) putchar(x+'0');
	else write(x/10),putchar(x%10+'0');
}

int main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
    cin>>n>>m>>k>>t;
    F(i,0,n-1) cin>>s[i];
    F(i,0,n-1){
        F(j,0,k-1){
            v[i][j]=(s[i][j]==t[j])?1:0;
        }
        trie.insert(v[i]);
    }
    cin>>q;
    while(q--){
        int i,j;
        cin>>i>>j;
        i--,j--;
        trie.remove(v[i]);
        if(s[i][j]=='o') s[i][j]='x';
        else s[i][j]='o';
        v[i][j]=(s[i][j]==t[j])?1:0;
        trie.insert(v[i]);
        if(trie.check(i)) cout<<"Yes\n";
        else cout<<"No\n";
    }
    return 0;
}
```
:::

---

### 题解 4：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：Fractured_Angel（UID 1523218）
- 发布时间：2026-09-13 11:26
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/b3bnq96q

bitset 神力！

首先你肯定会 $O(nkq)$ 的模拟，就是每次询问暴力对于每个选手与每个问题模拟一遍。

考虑将这些人的回答和问题答案压位，对于每个问题，参赛者的相同为 $1$，不同为 $0$。每次询问先翻转这个问题的某一位，然后模拟时维护一个未确定者的集合，如果答对的人不超过 $m$ 就把答对的人从未定者中移出，否则答错的淘汰。

然后这相当于按位异或和按位与，可以用 bitset 优化。时间复杂度 $O(\frac{nkq}{w})$，但是常数极小，加上 AT 神机可过。

[Submission](https://atcoder.jp/contests/abc475/submissions/79218910)

---

### 题解 5：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：Lovya（UID 555868）
- 发布时间：2026-09-13 16:54
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/2vao9zwa

:::info[题目大意]{open}

有 $n$ 名参赛者，$k$ 道判断题，最多 $m$ 人晋级。

晋级规则按题目顺序 $1 \to k$ 执行。

初始时所有人状态为未决定。

对于第 $k$ 题，若已晋级人数与本题未决定且答对人数之和 $\le m$，则所有答对本题者晋级；否则，所有本题答错者淘汰。

剩余未决定者最终全部淘汰。

有 $q$ 次修改，每次翻转某参赛者的某题答案，并询问该参赛者是否晋级。

:::

定义 $is_{i,j} = [S_{i,j} = T_j]$，即第 $i$ 人第 $j$ 题是否答对。

每个人对应一个长度为 $k$ 的 01 串。

将所有人的 01 串插入一棵 01-Trie。

第 $i$ 层对应第 $i$ 题，边 $1$ 表示本题答对，边 $0$ 表示本题答错，每个节点维护子树人数 $cnt$。

在第 $i$ 层节点，若已晋级人数 $s$ 与右子树人数 $\le m$，右子树全体晋级；否则，左子树全体淘汰。

对第 $x$ 个人，我们沿着它的 01 串在 Trie 上走。

在第 $i$ 层时：

- 若已晋级人数 $s$ 与右子树人数 $\le m$，且 $is_{x,i}=1$，则直接判断第 $x$ 个人晋级成功；

- 该层已晋级人数 $s$ 与右子树人数 $>m$，且 $is_{x,i}=0$，则直接判断第 $x$ 个人晋级失败；

- 走到叶子仍未决定，则判断第 $x$ 个人晋级失败。

建 Trie 的时间复杂度是 $O(nk)$ 的，单次修改和查询的时间复杂度是 $O(k)$ 的，总的时间复杂度是 $O((n+q)k)$ 的，可以通过这道题。

:::info[code]
```cpp line-numbers
#include<iostream>
#include<cstdio>
#include<cmath>
using namespace std;
int n,m,k,T,x,y,w_num,w_cnt[6000005],w_id[6000005][2];
bool w_is[30005][205];
char s[205],t[205];
void w_insert(int x)
{
	int p=0;
	for(int i=1;i<=k;i++)
	{
		if(!w_id[p][w_is[x][i]])
//		{
			w_id[p][w_is[x][i]]=++w_num;
//			printf("id[%d][%d]=%d\n",p,w_id[x][i],w_num);
//		}
		p=w_id[p][w_is[x][i]];
		w_cnt[p]++;
//		printf("cnt[%d]++\n",p);
	 } 
}
void w_delete(int x)
{
	int p=0;
	for(int i=1;i<=k;i++)
	{
		p=w_id[p][w_is[x][i]];
		w_cnt[p]--;
//		printf("cnt[%d]--\n",p);
	 } 
}
bool w_query(int x)
{
	int p=0;
	int s=0;
	for(int i=1;i<=k;i++)
	{
//		printf("i=%d:\n",i);
//		printf("s=%d,cnt[1]=%d\n",s,w_cnt[w_id[p][1]]);
		if(s+w_cnt[w_id[p][1]]<=m)
		{
			if(w_is[x][i])
				return 1;
			s+=w_cnt[w_id[p][1]];
			p=w_id[p][0];
		}
		else
		{
			if(!w_is[x][i])
				return 0;
			p=w_id[p][1];
		}
	} 
	return 0;
}
int main()
{
	scanf("%d %d %d %s",&n,&m,&k,t+1);
	for(int i=1;i<=n;i++)
	{
		scanf("%s",s+1);
		for(int j=1;j<=k;j++)
			w_is[i][j]=s[j]==t[j];
	}
	for(int i=1;i<=n;i++)
		w_insert(i);
	scanf("%d",&T);
	while(T--)
	{
		scanf("%d %d",&x,&y);
		w_delete(x);
		w_is[x][y]^=1;
//		for(int i=1;i<=n;i++)
//		{
//			for(int j=1;j<=k;j++)
//				printf("%d",w_is[i][j]);
//			printf("\n");
//		}
		w_insert(x);
		if(w_query(x))
			printf("Yes\n");
		else
			printf("No\n");
//		printf("\n");
	}
	return 0;
}
```
:::

---

### 题解 6：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-09-13 18:58
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/sty5js6r

这期神了。

首先大家都会写 $O(QNK)$ 的暴力。考虑怎么优化。

开 $K$ 个 bitset，第 $i$ 个 bitset 存储一个长度为 $N$ 的 $01$ 序列表示这 $N$ 个人在第 $i$ 题的通过情况。

每次询问开 $3$ 个 bitset 维护通过的人，未通过的人和未确定的人，然后按照题意模拟（？）即可。

时间复杂度 $O\left(\dfrac{QNK}{w}\right)$，看上去高达 $4.6 \times 10^9$，实则因为 AT 神机，直接过了。

[submission](https://atcoder.jp/contests/abc475/submissions/79210518)

---

### 题解 7：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：manboo（UID 1276888）
- 发布时间：2026-09-13 08:34
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/ocfsp71j

# 题意

有 $N$ 个人，通过人数上限为 $M$，有 $K$ 道题，给定每道题的正确答案为 `o` 或 `x`，以及每个人对每道题的回答为 `o` 或 `x`。

每个人只能是通过者、未通过者、待定者中的一种。通过者的确定流程如下：

- 初始所有人为待定者。

- 令 $k$ 顺次等于 $1, 2, \dots, K$。

  - 若通过者的数量，加上待定者中正确回答第 $k$ 道题的人数，没有超过 $M$，则所有正确回答第 $k$ 道题的待定者都成为通过者。

  - 否则，所有错误回答第 $k$ 道题的待定者都成为未通过者。

- 最后，所有待定者都成为未通过者。

进行 $Q$ 次询问，每次给出 $i, j$，将第 $i$ 个人对第 $j$ 道题的回答由 `o` 变 `x` 或由 `x` 变 `o`，然后回答第 $i$ 个人是否是通过者。

数据范围：$1 \le M \le N \le 3 \times 10^4, 1 \le K \le 200, 1 \le Q \le 5 \times 10^4, 1 \le i \le N, 1 \le j \le K$。

# 思路

通过每个人的回答与每道题的正确答案，可以得到每个人的回答是否正确。令正确为 $0$，不正确为 $1$，则每个人的作答情况构成一个长度为 $K$ 的 $01$ 字符串。

多串问题，通常会放到 trie 树上考虑。我们建出这些 $01$ 字符串的 trie 树，令 $0$ 为左儿子，$1$ 为右儿子。发现题目所描述的流程可以放到 trie 树上：

- 钦定 $p$ 为当前节点，表示有且仅有经过点 $p$ 的字符串为待定者，其初始为根节点。令 $ls, rs$ 代表点 $p$ 的左右儿子，$cnt_p$ 代表经过点 $p$ 的字符串数。设 $p$ 处于第 $k$ 层（从 $0$ 开始）。

- 若 $cnt_{ls} \le M$，则正确回答第 $k + 1$ 道题的待定者都成为通过者，标记 $ls$ 为 $1$，$p$ 走向 $rs$，令 $M \leftarrow M - cnt_{ls}$。

- 否则，错误回答第 $k$ 道题的待定者都成为未通过者，标记 $rs$ 为 $0$，$p$ 走向 $ls$，令 $M$ 不变。

- 注意判断是否有 $ls$ 或 $rs$。若 $p$ 没有 $ls$ 和 $rs$，则标记 $p$ 为 $0$，结束。

在这样一个流程下，每个字符串在 trie 树的路径上，都有且仅有一个标记。那么，第 $i$ 个人是通过者，当且仅当该标记为 $1$。

那么，$Q$ 次询问也就好做了，等价于 trie 树上删除一个原有字符串，插入一个新字符串，然后求答案。这些操作都是 $O(K)$ 的，故时间复杂度为 $O(QK)$。

# 代码

```c++
const int N = 30005, K = 205, Q = 50005;
struct Trie{
	int tot;
	struct node{
		int son[2];
		int cnt;
		int flag;
	}o[(N + Q) * K];
	inline void insert(int s[], int &n){
		int p = 0;
		for(int i = 1; i <= n; i++){
			if(!o[p].son[s[i]]) o[p].son[s[i]] = ++tot;
			p = o[p].son[s[i]];
			++o[p].cnt;
		}
	}
	inline void del(int s[], int &n){
		int p = 0;
		for(int i = 1; i <= n; i++){
			p = o[p].son[s[i]];
			--o[p].cnt;
		}
	}
	inline bool check(int &n, int s[], int m, int &q){
		int p = 0;
		for(int i = 1; i <= n; i++){
			if(o[p].son[0] && o[o[p].son[0]].cnt){
				if(o[o[p].son[0]].cnt <= m){
					m -= o[o[p].son[0]].cnt;
					o[o[p].son[0]].flag = q;
					if(o[p].son[1] && o[o[p].son[1]].cnt) p = o[p].son[1];
					else break;
				}
				else p = o[p].son[0];
			}
			else if(o[p].son[1] && o[o[p].son[1]].cnt) p = o[p].son[1];
			else break;
		}
		p = 0;
		for(int i = 1; i <= n; i++){
			p = o[p].son[s[i]];
			if(o[p].flag == q) return true;
		}
		return false;
	}
}trie;
int n, m, k;
char t[N], s[N];
int ins[N][K];
signed main(){
	n = read(), m = read(), k = read();
	scanf("%s", t + 1);
	for(int i = 1; i <= n; i++){
		scanf("%s", s + 1);
		for(int j = 1; j <= k; j++)
			if(s[j] == t[j]) ins[i][j] = 0;
			else ins[i][j] = 1;
		trie.insert(ins[i], k);
	}
	for(int q = read(); q; q--){
		int i = read(), j = read();
		trie.del(ins[i], k);
		ins[i][j] ^= 1;
		trie.insert(ins[i], k);
		puts(trie.check(k, ins[i], m, q) ? "Yes" : "No");
	}
	return 0;
}
```

---

### 题解 8：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：medal_dreams（UID 1271321）
- 发布时间：2026-09-13 21:38
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/qb135b4k

省流：$O(\frac{nqk}{w})$ 卡常过了。

## 简要题意

有 $n$ 个人，做 $k$ 道题，每道题只有对和错，给出每个人的做题情况和答案，从中选拔最多 $m$ 个人，选拔的规则如下：

从 $1 \sim k$ 依次枚举每一道题：

- 如果之前被选拔上的人与做对这一道题的人的并集大小 $\le m$ 个，那么就将做对这一道题的人加入被选拔上的人。
- 如果 $> m$，则没做对这道题的人永远无法加入被选拔上的人。

现在有 $q$ 次更改，每次给出一个人和其修改的题，将这个题的状态转变，求这个人改变这个题的状态后能否成为被选拔上的人，修改对后面询问有影响。

## 思路

考虑主要是题的影响，我们考虑对每个题用一个大小为 $n$ bitset 记录每个人这个题是否答对了。

那么修改是好修改的，考虑判断这个人是否被选拔上了，令 $can$ 为当前可以被选拔的人，$now$ 为当前被选拔上的人，那么我们枚举每一道题，令 $T$ 为当前这道题做对了并且可以被选拔上的人，那么我们只需要判断 $now \bigoplus T$ 中 $1$ 的个数是否 $> m$ 即可，其中 $\bigoplus$ 表示按位或操作：

- $> m$，则说明此时没做对的都不行，因为我们记录的是可以被选拔上的，故有 $can \bigotimes b_j$，其中 $b_j$ 是第 $j$ 题的每个人是否答对了，$\bigotimes$ 表示按位与操作。
- $\le m$ 则说明此时直接加入即可，则 $now \leftarrow now \bigoplus T$。

每次将 $now$ 全赋值为 $0$，$can$ 全赋值为 $1$ 即可。

最后判断这个编号的人是否在被选拔的人里即可。

但是，这个时间复杂度太大了！会 TLE 最后一个点。但是！只 TLE 一个点，我们尝试卡常，发现其他的卡常似乎要么不快要么错误，考虑手写 bitset。

我们让一个 unsigned long long 每一位表示一个位置，那么位置 $i$ 就在第 $(i \div 2^6)$ 个下标的 $(i \mod 64)$ 位。

那么 set 操作就是在这一位进行按位或操作，flip 就是 这一位进行按位异或操作，个数使用 __builtin_popcountll 对每一个下标求和即可。

## code

<https://atcoder.jp/contests/abc475/submissions/79249937>

---

### 题解 9：AT_abc475_e Quiz Competition: Qualifiers题解

- 作者：sword7level（UID 907430）
- 发布时间：2026-09-12 22:25
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/58lebjkd

### 题意：
有 $n$ 个人，有 $k$ 道题，每道题只有 `o` 和 `x` 两种答案，给出每个人的答案和标准答案。给定一个 $m$，从前往后对于每道题判断若当前通过人数加本题正确人数小于等于 $m$，那么本题正确的全部通过，其他人继续竞选。否则该题错的人直接淘汰。最后剩下的人淘汰。有 $q$ 次修改，每次修改给出 $i\ j$ 表示将第 $i$ 个人的第 $j$ 道题答案反转，你需要对于每次询问输出第 $i$ 个人是否被选上。
### 题目分析：
根据题目竞选规则，我们发现他是比从前往后的题目是否正确，**至少正确一个题**，选择小于等于 $m$ 个人。相当于把正确视作 $0$，错误视作 $1$，选择字典序前 $m$ 小的。若排序后有第 $k$ 个人（$k\leq m$），第 $z$ 个人（$z>m$），两人答案相同，那么就把这样相同答案的人全部剔除。注意判断至少有一题做对即可。

我们可以根据这个策略先写一个简单的冒泡，但我们发现这样最坏时间复杂度是 $O(nmk)$，无法通过。我们考虑使用可重集来排序，把所有人分成选上的和没选上的集合即可快速求解。
### 代码：
#### 能得大部分分的冒泡法（无法通过）：
```cpp

#include<bits/stdc++.h>
using namespace std;
const int N=3e4+10;
int n,k,m,q,pos[N],x,y;
string s[N],t;
struct node{
	string cor;
	int id;
}c[N];
inline bool cmp(node a,node b){
	return a.cor<b.cor;
}
inline char calc(char x){
	if(x=='1') return '0';
	else return '1';
}
signed main(){
	// step 1、读题、声明变量
	cin.tie(0);cout.tie(0);
	ios::sync_with_stdio(false);
	// step 2、输入
	cin>>n>>m>>k>>t;
	for(int i=1;i<=n;i++){
		cin>>s[i];
		c[i].id=i;
		for(int j=0;j<k;j++){
			if(s[i][j]==t[j]) c[i].cor+='0';
			else c[i].cor+='1';
		}
	} 
	sort(c+1,c+1+n,cmp);
	for(int i=1;i<=n;i++) pos[c[i].id]=i;
	//for(int i=1;i<=n;i++) cout<<c[i].cor<<'\n';
	// step 3、处理
	string no="";
	for(int i=1;i<=k;i++) no+='1';
	cin>>q;
	while(q--){
		cin>>x>>y;
		c[pos[x]].cor[y-1]=calc(c[pos[x]].cor[y-1]);
		for(int i=pos[x]-1;i>=1;i--){
			if(c[i+1].cor<c[i].cor){
				swap(pos[c[i+1].id],pos[c[i].id]);
				swap(c[i+1],c[i]);
			}else break;
		}
		for(int i=pos[x]+1;i<=n;i++){
			if(c[i-1].cor>c[i].cor){
				swap(pos[c[i-1].id],pos[c[i].id]);
				swap(c[i-1],c[i]);
			}else break;
		}
		//cout<<c[pos[x]].cor<<' '<<ans<<'\n';
		if(pos[x]<=m && c[pos[x]].cor!=c[m+1].cor && c[pos[x]].cor!=no) cout<<"Yes\n";
		else cout<<"No\n";
	}
	// step 4、输出
	
	return 0;
}


```
#### 正确代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=3e4+10;
int n,m,k,q,x,y;
string s[N],cor[N],t;
multiset<string> s1,s2;
inline char calc(char x){
	if(x=='1') return '0';
	else return '1';
}
signed main(){
	// step 1、读题、声明变量
	cin.tie(0);cout.tie(0);
	ios::sync_with_stdio(false);
	// step 2、输入
	cin>>n>>m>>k>>t;
	for(int i=1;i<=n;i++){
		cin>>s[i];
		string mask="";
		for(int j=0;j<k;j++){
			if(t[j]==s[i][j]) mask+='0';
			else mask+='1';
		}
		cor[i]=mask;
		s1.insert(mask);
	} 
	// step 3、处理
	while(s1.size()>m){
		auto it=prev(s1.end());
		s2.insert(*it);
		s1.erase(it);
	}
	cin>>q;
	string no="";
	for(int i=1;i<=k;i++) no+='1';
	while(q--){
		cin>>x>>y;
		string oc=cor[x],nc=cor[x];
		nc[y-1]=calc(nc[y-1]);
		auto it1=s1.find(oc);
		if(it1!=s1.end()) s1.erase(it1);
		else{
			auto it2=s2.find(oc);
			if(it2!=s2.end()) s2.erase(it2);
		}
		s1.insert(nc);
		cor[x]=nc;
		while(s1.size()>m){
			auto it=prev(s1.end());
			s2.insert(*it);
			s1.erase(it);
		}
		if(s1.size()==m && !s2.empty() && *s1.rbegin()>*s2.begin()){
			string maxv=*s1.rbegin(),minv=*s2.begin();
			s1.erase(prev(s1.end()));
			s2.erase(s2.begin());
			s1.insert(minv);s2.insert(maxv);
		}
		bool topm=(s2.empty() || nc<*s2.begin()),hc=(nc!=no);
		if(topm && hc) cout<<"Yes\n";
		else cout<<"No\n";
	}
	// step 4、输出
	
	return 0;
}
```

---

### 题解 10：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：pipilong2024（UID 1258210）
- 发布时间：2026-09-13 10:49
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/8ax6oxxa

### 前言
perf 场均 2000+ 的四勾同学 10min 秒了这题，在紧接着迅速过 F 后，号突然暴毙，肯定是自己注销了。

我好像花了超过半个小时才过这题，写篇题解记录一下。
### 题目分析
发现 $K$ 的范围并不大，所以对于每次修改后如果能快速维护每个题做对或做错的人数，并快速染色（即提前确定是否晋级），暴力处理每道题是可以接受的。

容易发现对于每道题，若将做对和做错的人分为两类，必然会有一类提前染色，若当前已晋级的人数加上本题做对人的总数不超过 $M$，则将做对的人提前锁定晋级，否则将做错的人提前锁定不晋级。

那么考虑开一个 01 Trie，每次修改单个人的答案复杂度是 $O(K)$ 的，下面考虑快速处理“确定晋级者”的过程。

不妨多开一个数组用于记录对于第 $i$ 道题目，如何选择**不会被提前染色**。依次处理每道题目，从根节点往不会被提前染色的子节点跳（被提前染色的子树是否晋级已经确定了，不必继续考虑），利用节点存储的左右子树大小信息，以快速确定每道题的染色情况（即是提前将做对的人晋级，还是将做错的人不晋级）。

纸面叙述较难理解，具体参考代码。
### Code
:::success[AC]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int maxn = 3e4 + 10, maxk = 210;
int N, M, K;
int T[maxk], S[maxn][maxk], P[maxk];
struct Node {
	int ch[2];
	int cnt;//子树大小
};
vector<Node> trie;
void insert(int i) {
	int node = 0;
	trie[node].cnt++;
	for (int j = 1; j <= K; j++) {
		int c = S[i][j];
		if (trie[node].ch[c] == -1) {
			trie[node].ch[c] = trie.size();
			trie.push_back({{-1, -1}, 0});
		}
		node = trie[node].ch[c];
		trie[node].cnt++;
	}
}
void remove(int i) {
	int node = 0;
	trie[node].cnt--;
	for (int j = 1; j <= K; j++) {
		int c = S[i][j];
		node = trie[node].ch[c];
		trie[node].cnt--;
	}
}
signed main() {
	ios::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	string tmp;
	cin >> N >> M >> K;
	cin >> tmp, tmp = "-" + tmp;
	for (int i = 1; i <= K; i++) T[i] = (tmp[i] == 'x');//答案
	trie.reserve(N * K + 5);
	trie.push_back({{-1, -1}, 0});
	for (int i = 1; i <= N; i++) {
		cin >> tmp, tmp = "-" + tmp;
		for (int j = 1; j <= K; j++) S[i][j] = (tmp[j] == 'x');
		insert(i);
	}
	int Q;
	cin >> Q;
	while (Q--) {
		int i, j;
		cin >> i >> j;
		remove(i), S[i][j] = 1 - S[i][j], insert(i);//更新单个人的答案
		int sum = 0, node = 0;
		for (int k = 1; k <= K; k++) {
			int ans = T[k];
			int cnt = 0;
			if (node != -1 && trie[node].ch[ans] != -1) cnt = trie[trie[node].ch[ans]].cnt;//获得所有未被染色且做对的人数（当前子树内的所有人必然均未被染色）
			if (sum + cnt <= M) P[k] = 1 - ans, sum += cnt;//已晋级人数加上本题做对人数
			else P[k] = ans;
			if (node != -1) node = trie[node].ch[P[k]];
		}
		bool flag = 0;
		for (int k = 1; k <= K; k++) {
			if (S[i][k] != P[k]) {
				if (P[k] != T[k]) flag = 1;
				else flag = 0;
				break;
			}
		}
		cout << (flag ? "Yes" : "No") << "\n";
	}
	return 0;
}
```
:::

---

### 题解 11：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：Antarctica_Oabaijnaw（UID 939957）
- 发布时间：2026-09-13 19:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/uruscdcd

为什么你们的 bitset 常数都那么小啊……

显然可以预处理对于每道题 $i$，每个选手的答对和答错状态 $cpt_i$，存成 bitset，答错为 0，答对为 1。每次修改反转某个 bitset 某一位的状态。随后我们就可以暴力跑了。对于每个问题，先维护一个 $unk$ 表示在此问题时尚未确认是否晋级或淘汰的人是哪些。然后就可以对每个问题先求此时先前尚未晋级或淘汰的人中哪些人答对了，然后根据总人数是否满 $m$ 再分别改 $unk$ 即可。经过一番卡常，得到了以下 TLE *1 的代码——

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,k,q;
string s[30005],t;
bitset<30005>cpt[205],tmp,unk;
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m>>k;
	cin>>t;
	t=' '+t;
	for(int i=1;i<=n;i++)cin>>s[i],s[i]=' '+s[i];
	for(int j=1;j<=k;j++){
		cpt[j].reset();
		for(int i=1;i<=n;i++)cpt[j][i]=(s[i][j]==t[j]);
	}
	cin>>q;
	while(q--){
		int i,j;
		cin>>i>>j;
		cpt[j].flip(i);
		int atot=0;
		bool flag=false;
		unk.set();
		for(int x=1;x<=k;x++){
			tmp=(cpt[x]&unk);
			int ct=tmp.count();
			if(atot+ct<=m){
				unk^=tmp,atot+=ct;
				if(tmp[i]==1){
					flag=true;
					break;
				}
			}else{
				unk=tmp;
				if(tmp[i]==0){
					flag=false;
					break;
				}
			}
		}
		if(flag)cout<<"Yes\n";
		else cout<<"No\n";
	}
}
```

时间复杂度 $O(\frac{nmq}{w})$。

于是 ABC 止步于此，事后拷问 deepseek 得到一个神仙做法——

我们发现 $unk$ 中 1 的个数衰减极快，于是可以用一个计数器 $ucnt$ 维护 $unk$ 中 1 的个数，当 $ucnt$ 小于某个阈值 $B$ 时直接 `_Find_first()` + `_Find_next()` 即可。

$O(\frac{nmq}{w})\to O(\text{gunmu})$，遂 1971 ms 卡过。

~~空悲切~~。（幸好是 UNR）

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,k,q;
string s[30005],t;
bitset<30005>cpt[205],tmp,unk;
const int B=200;
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m>>k;
	cin>>t;
	t=' '+t;
	for(int i=1;i<=n;i++)cin>>s[i],s[i]=' '+s[i];
	for(int j=1;j<=k;j++){
		cpt[j].reset();
		for(int i=1;i<=n;i++)cpt[j][i]=(s[i][j]==t[j]);
	}
	cin>>q;
	while(q--){
		int i,j;
		cin>>i>>j;
		cpt[j].flip(i);
		int atot=0,ucnt;
		bool flag=false;
		unk.set();
		ucnt=unk.size();
		for(int x=1;x<=k;x++){
			if(ucnt>B){
				tmp=(cpt[x]&unk);
				int ct=tmp.count();
				if(atot+ct<=m){
					unk^=tmp,atot+=ct,ucnt-=ct;
					if(tmp[i]==1){
						flag=true;
						break;
					}
				}else{
					unk=tmp,ucnt=ct;
					if(tmp[i]==0){
						flag=false;
						break;
					}
				}
			}else{
				int ct=0,pos=unk._Find_first();
				vector<int>tsubs;
				while(pos<=n){
					if(cpt[x][pos])ct++;
					tsubs.push_back(pos);
					pos=unk._Find_next(pos);
				}
				if(atot+ct<=m){
					atot+=ct,ucnt-=ct;
					for(auto id:tsubs){
						if(cpt[x][id]){
							unk[id]=0;
							if(id==i){
								flag=true;
								break;
							}
						}
					}
				}else{
					ucnt=ct;
					for(auto id:tsubs){
						if(!cpt[x][id]){
							unk[id]=0;
							if(id==i){
								flag=false;
								break;
							}
						}
					}
				}
			}
		}
		if(flag)cout<<"Yes\n";
		else cout<<"No\n";
	}
}
```

---

### 题解 12：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：lucius1（UID 934894）
- 发布时间：2026-09-14 21:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dmdbtjxv

> 怎么没有pbds，补一个。

评价：比 F 难很多。

首先观察什么人会被选上。发现如果把答题结果看成二进制数字，其实被选上就是**严格前 $m$ 大的**二进制数，换句话说就是如果某个二进制数满足**大于等于这个二进制数的数字个数（包含本身）$\leq m$，那么他入选。** 

所以我们要做的就是维护二进制数的排名。有以下几个问题：

+ 如果直接存二进制数，$K \leq 200$，$2^{200}$ 连 `__int128` 都存不下咋整？直接 `string` 记录二进制数本身，用 `string` 自带的字典序比较即可。
+ 我们要支持插入、删除、求排名。用什么数据结构去维护呢？~treap即可~ pbds即可。[不会pbds的看这里。](https://oiwiki.org/lang/pb-ds/tree/)
+ 写完发现样例3炸了怎么办？这是因为如果一个人全错了，那么他一定是选不上的。特判一下即可。

那么这道题就~愉快的~做完啦！

[场切代码link](https://atcoder.jp/contests/abc475/submissions/79215575)

跑了96ms，简直飞快。能比 01-Trie 快非常多（01-Trie 大多 200ms 左右）。跟 1900ms bitset 比更是高下立判。

---

### 题解 13：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：Berd__（UID 959419）
- 发布时间：2026-09-13 15:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/61ot6hop

## AtCoder abc475 E题题解

### 初步思路

做一道题，首先要观察数据范围。

这道题的数据范围很明确，观察可知 $O((N+Q)K)$ 对于这道题完全可行。于是这启示我们，可以通过预处理 $O(NK)$，每次询问 $O(K)$ 的时间复杂度解决本题。

### 转化 & 算法

首先很容易想到第一个转化，将所有人的答案简化成一个 $01$ 序列，也就是第 $i$ 个人的第 $j$ 题正确则 $s_{i,j}=1$，反之 $s_{i,j}=0$。

我们发现，难点在于无法确定有多少**未确定状态**的参与者当前题是正确的。那么，我们就自然想到我们要实现一种数据结构，能够查询答案以某个特定序列为前缀且答案中本题正确的参与者有多少。

看到这个你就想到了字典树。因为字典树能做的事类似，也就是查询某个字符串的出现次数。

所以我们建立一棵 01-Trie 树，Trie 树上的每个叶子节点记录当前节点对应的答案串有多少个人；所有节点记录一个 $siz_i$，表示以该节点代表的答案串为答案前缀的人共有多少。开始时叶子节点的 $siz$ 等于该节点所对应答案串的数量，初始化时一遍 DFS 即可求出所有节点的 $siz$。

这里，我们钦定节点 $i$ 的左儿子为 $son_{i,0}$，右儿子为 $son_{i,1}$。

### 具体实现

我们直接顺着字典树往下走，那么如果我们设当前走过的串是所有未确定参与者的答案共同前缀串，记录一个 $sum$，表示当前已经通过的参与者总数，每次查询时初始为 $0$。

对于每个我们到达的节点 $i$，将 $i$ 记下，并且：
- 如果 $siz_{son_{i,1}}+sum\le M$，那么 $sum\leftarrow sum+siz_{son_{i,1}}$，当前节点变为 $son_{i,0}$。
- 否则，$sum$ 不变，当前节点变为 $son_{i,1}$。

执行结束之后，所有我们到达的节点在 Trie 树上构成一条链。那我们想知道某个人是否通过，只需要判断这个人的答案串所对应的节点是否**严格**在这条链的右侧即可。

我们发现这个的实现有点困难。反向思考可知，某个人的答案串所对应的节点是否严格在这条链的右侧，等价于这个答案串所对应的叶子节点及其右侧所有叶子节点 $siz$ 的和是否小于等于 $M$，这个的代码写起来就简单得多，按照当前串一路走下去并同步记录一个 $S$，若当前节点是父节点的左儿子，则把 $S$ 加上右儿子的 $siz$，最终判断 $S$ 是否小于等于 $M$ 即可，每次查询复杂度 $O(K)$。

修改的话，直接删除原串并加入新串即可，复杂度同样是 $O(K)$。

### 警示后人

- 修改时要同步修改原串。
- 全 $0$ 的串不能成为通过者，即便以上条件成立。

### 代码

码风较差，勿喷。

```cpp
#include<bits/stdc++.h>
#define int long long
#define qrw ios::sync_with_stdio(0),cin.tie(0)
#define endl '\n'
#define MOD 998244353
using namespace std;
int n,m,k;
bool s[100005][205],t[205];
int q;
char c;
//trie
int son[20000005][2],cnt,sum[20000005],siz[20000005];
int dfs(int x){
    if(!son[x][0]&&!son[x][1]) return siz[x]=sum[x];
    return siz[x]=(son[x][0]==0?0:dfs(son[x][0]))+(son[x][1]==0?0:dfs(son[x][1]));
}
void del(int dep,int x,int idx){
    if(dep==k){
        sum[x]--,siz[x]--;
        return;
    }
    del(dep+1,son[x][s[idx][dep+1]],idx);
    if(siz[son[x][s[idx][dep+1]]]==0) son[x][s[idx][dep+1]]=0;
    siz[x]--;
}
void add(int dep,int x,int idx){
    if(dep==k){
        sum[x]++,siz[x]++;
        return;
    }
    add(dep+1,son[x][s[idx][dep+1]]?son[x][s[idx][dep+1]]:son[x][s[idx][dep+1]]=++cnt,idx);
    siz[x]++;
}
int qur(int x){
    int ans=0,cur=0;
    for(int dep=1;dep<=k;dep++){
        int bit=s[x][dep];
        if(bit==0&&son[cur][1]) ans+=siz[son[cur][1]];
        cur=son[cur][bit];
        if(cur==0) break;
    }
    if(cur) ans+=sum[cur];
    return ans;
}
signed main() {
	qrw;
    cin>>n>>m>>k;
    for(int i=1;i<=k;i++){
        cin>>c;
        t[i]=(c=='o'?1:0);
    }
    for(int i=1;i<=n;i++){
        int cur=0;
        for(int j=1;j<=k;j++){
            cin>>c;
            s[i][j]=!((c=='o'?1:0)^t[j]);
            if(son[cur][s[i][j]]==0){
                son[cur][s[i][j]]=++cnt;
            }
            cur=son[cur][s[i][j]];
        }
        sum[cur]++;
    }
    dfs(0);
    cin>>q;
    while(q--){
        int a,b;
        cin>>a>>b;
        del(0,0,a);
        s[a][b]^=1;
        add(0,0,a);
        int r=qur(a);
        bool az=1;
        for(int j=1;j<=k;j++){
            if(!(az=!s[a][j])) break;
        }
        if(!az&&r<=m) cout<<"Yes"<<endl;
        else cout<<"No"<<endl;
    }
	return 0; 
}
```

---

### 题解 14：ABC475E ！？选选？！

- 作者：hlw7902（UID 970712）
- 发布时间：2026-09-13 09:35
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9cadlsxt

本题解提供提示。
:::info[提示 1]
一次选拔的过程相当于不断缩小范围，先考虑这个怎么模拟。
:::
:::info[提示 2]
每个人的答案只有 o 和 x，类似于二叉树。可以试着使用数据结构存储人的信息。
:::
:::info[提示 3]
可以使用字典树，存储某个状态下的总人数。
:::
:::success[正解]
根据题意，每道题的步骤结束之后，当前没确定的人选择答案的前缀一定相同，手玩验证即可。这启发我们使用字典树。字典树上每个节点代表以它为根的子树内有多少个人，即有多少个人答案的前缀是某个值。查询时，维护当前选了多少个人，根据题意模拟，顺便判断当前的人能不能通过。

修改的时候，把旧的字符串在字典树上减 $1$，把新的字符串加 $1$ 即可。

时间复杂度 $\Omicron(NK+QK)$，可以通过。
:::
:::success[AC Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef pair<int,int> pii;
const int N=3e4+10;
int siz[N*305],lc[N*305],rc[N*305];//以它为根的人数有多少个 
int m,n,k,rt,ans,idx,q;
string t,s[N],cur;
void modify(int &i,int florr,int val){
	if(!i)i=++idx;
	siz[i]+=val;
	if(florr>=k)return;
	if(cur[florr]=='o')modify(lc[i],florr+1,val);
	else modify(rc[i],florr+1,val);
}
void find(int i,int florr,int tot){
	if(florr>=k)return;
	if(t[florr]=='o'){
		if(tot+siz[lc[i]]<=m){
			if(cur[florr]=='o'&&!ans)ans=1;
			find(rc[i],florr+1,tot+siz[lc[i]]);
		}else{
			if(cur[florr]=='x'&&!ans)ans=-1;
			find(lc[i],florr+1,tot);
		}
	}else{
		if(tot+siz[rc[i]]<=m){
			if(cur[florr]=='x'&&!ans)ans=1;
			find(lc[i],florr+1,tot+siz[rc[i]]);
		}else{
			if(cur[florr]=='o'&&!ans)ans=-1;
			find(rc[i],florr+1,tot);
		}
	}
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n>>m>>k>>t;
	for(int i=1;i<=n;i++){
		cin>>s[i];cur=s[i];
		modify(rt,0,1);
	}
	cin>>q;
	while(q--){
		int i,j;cin>>i>>j;j--;
		cur=s[i],modify(rt,0,-1);
		if(s[i][j]=='o')s[i][j]='x';
		else s[i][j]='o';
		cur=s[i],modify(rt,0,1);
		ans=0;find(rt,0,0);
		if(ans==1)cout<<"Yes\n";
		else cout<<"No\n";
	}
	return 0;
}


```
:::

---

### 题解 15：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：chrispang（UID 786127）
- 发布时间：2026-09-15 12:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ntdyeg3w

观察题目，可以发现一个关键性质：

> 若选手想在第 $p$ 轮结束后**仍然**处于待定状态，那么 TA 前 $p$ 轮的回答序列一定是**唯一确定**的。这个性质适用于所有选手。

为什么呢？

我们假设在第 $p$ 轮开始前已经有 $w$ 个选手胜出（晋级），此时在待定选手中，有 $c$ 个人答对了第 $p$ 题，选拔会分成两种情况：

- **录取局**（$w + c \le M$）：本轮答对的人将全部晋级。因此，选手若想在第 $p$ 轮结束后继续保持待定，TA 在这一轮**必须答错**；所有答错的选手都会在第 $p$ 轮结束后继续留在待定池中。
- **淘汰局**（$w + c > M$）：本轮答错的人将全部淘汰。因此，选手若想在第 $p$ 轮结束后继续保持待定，TA 在这一轮**必须答对**；所有答对的选手都会在第 $p$ 轮结束后继续留在待定池中。

由此可得：在整场选拔过程中，**能够存活到第 $k$ 题的待定选手，在前 $k-1$ 题的答案序列必须完全相同且唯一确定**！

因此，我们可以考虑将所有选手的回答串插入一棵 01 字典树中维护。

对于每个询问，我们直接在字典树上暴力删除选手的旧回答串，并插入修改后的新串。在判断选手能否晋级时，我们只需从根节点出发模拟选拔流程，每一步查询当前“待定且答对”的人数，判断该轮是录取还是淘汰，并沿着“仍然待定的答案”继续在字典树上向下转移。

最后，比较选手串与该待定路径的第一个分歧点即可判定其生死。由于每次单点修改、重新模拟与判定的时间复杂度均为 $\mathcal{O}(K)$，因此总时间复杂度为 $\mathcal{O}(QK)$，可以通过本题。

[Code](https://atcoder.jp/contests/abc475/submissions/79250010)。

---

本文由 AI Studio 参与润色文章，保证本人贡献不小于 AI Studio 的贡献。

---

### 题解 16：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：FrozenRose（UID 1425632）
- 发布时间：2026-09-13 08:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4kqfmoqc

依旧忘打 ABC，依旧赛后看的时候一眼 E。

这题题意依旧难懂？直接简化题意：将所有人的答案按照标准答案换成 $\text 01$ 串（正确就是 `0`，否则为 `1`），然后题目就变成了删掉一个字符串再插入一个字符串的时候判断新插入的字符串在按照字典序排序后的最远可能下标是否小于等于 $M$。（最远是因为可能有多个相同的字符串）

一个 pb_ds 的事。（可恶为什么保留修改啊一开始看错题意了写了个二分）

嗯？没有过第三个样例？

哦原来如果一题没对直接被 ban 啊，那没事了加个特判。

好了这题做完了，去掉看错题的时间用时 $15$ min。

```cpp
#include<bits/stdc++.h>
#include<bits/extc++.h>
using namespace std;
using namespace __gnu_pbds;
#define int long long
struct node{string s;int id;};
bool operator<(node n1,node n2){return n1.s!=n2.s?n1.s<n2.s:n1.id<n2.id;}
tree<node,null_type,less<node>,rb_tree_tag,tree_order_statistics_node_update>S;map<string,int>mp;
const int N=30010,inf=1e9;
int n,m,k;string st,s[N],a[N],b[N];
bool cmp(string s1,string s2)
{
	for(int i=0;i<k;i++)
		if(s1[i]!=s2[i])return s1[i]<s2[i];
	return 1;
}
signed main()
{
	cin>>n>>m>>k>>st;
	for(int i=1;i<=n;i++)
	{
		cin>>s[i];
		for(int j=0;j<k;j++)
		{
			if(s[i][j]==st[j])a[i]+='0';
			else a[i]+='1';
		}
		S.insert({a[i],++mp[a[i]]});
	}
	string ban;for(int i=1;i<=k;i++)ban+='1';
	int q;cin>>q;
	while(q--)
	{
		int x,y;cin>>x>>y;y--;
		string ss=a[x];ss[y]^=1;
		auto it=S.lower_bound({a[x],0});
		S.erase(it);S.insert({ss,++mp[ss]});
		a[x]=ss;
		if(ss==ban)
		{
			cout<<"No"<<'\n';
			continue;
		}
		int res=S.order_of_key({ss,inf});
		if(res<=m)cout<<"Yes"<<'\n';
		else cout<<"No"<<'\n';
	}
}

---

### 题解 17：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：wwwidk1234（UID 728483）
- 发布时间：2026-09-14 10:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fw59v74m

![](https://cdn.luogu.com.cn/upload/image_hosting/1hnjd1r3.webp)

你怎么知道我 99min 过了 E（

首先把每个人的答案和正确答案逐位比较，相同就是 `1`，不同就是 `0`。于是每个人变成一个长度为 $k$ 的 0/1 串。

观察判定过程：如果满足条件，可以晋级，就直接把这些扔掉就可以了；如果没有满足条件就淘汰，然后淘汰的也可以扔掉了。可以发现，这就是在一棵二叉树上进行的操作，更准确地，这是是在一棵 0/1 Trie 上走：

- 当前所有还没被确定的人，一定共享某个前缀。
- 对于第 $j$ 题，看这个未确定集合里答对的人数。
- 如果晋级后满足阈值 $m$，那么这些答对的人全部晋级，未确定集合变成答错分支。
- 否则，答错的人全部淘汰，未确定集合变成答对分支。

于是我们只需要维护所有 0/1 串的 Trie，以及每个 Trie 节点上有多少个串经过。

修改怎么办？因为 $q$ 只有 $5\times 10^4$，$k$ 只有 $200$，每次暴力把这个人旧的串从 Trie 里删掉，翻转一位，再把新串插回去，然后从根开始模拟判定过程即可。每次 $O(k)$，总复杂度 $O((n+q)k)$。

判断这个人是否晋级：如果当前题选择的分支和他这一位不同（当前往晋级的方向走，他却被淘汰了；或者当前往本题答错的方向走，他却答对了），那么他就在这一步被确定。如果一直走到最后还没被确定，根据题意，他应该被淘汰。

代码里用 `bitset<K>` 存每个人的 0/1 串，Trie 节点 `cnt` 维护经过数量。注意删除旧串时 `cnt` 减一，插入新串时 `cnt` 加一。`NODE` 开 $2\times 10^7$ 够用。

<https://atcoder.jp/contests/abc475/submissions/79227195>

---

### 题解 18：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：inperfectTower（UID 928986）
- 发布时间：2026-09-13 08:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xfy43b4e

猎奇模拟题。

注意到操作是翻转一位，所以可以考虑直接把选手的答案变成“第 $i$ 个问题是否回答正确“，此时操作本质不变。

这时，如果把一个字符串 $s_i$ 看作是一个二进制数 $a_i$，`o` 是 $1$，`x` 是 $0$，则一个人 $i$ 会入选当且仅当：

- 大于等于 $a_i$ 的数至多有 $m$ 个；
- $a_i \ne 0$。

于是可以 01trie 维护。

::::info[code]
```cpp
#include <bits/stdc++.h>
//#define int ll
#define popc __builtin_popcount
#define ctz __builtin_ctz
#define lwb lower_bound
#define upb upper_bound
//#define DEBUG
using namespace std;
using ll = long long;

struct trie {
  int ch[16000016][2], sz[16000016], cnt;
  
  trie() : ch(), sz(), cnt(1) {}
  
  void add(string &x, int v) {
    int u = 1;
    sz[u] += v;
    for(int i = 0; i < x.size(); i++) {
      int tmp = (x[i] == 'o');
      if(!ch[u][tmp]) ch[u][tmp] = ++cnt;
      u = ch[u][tmp];
      sz[u] += v;
      //cout << x << ' ' << v << ' ' << u << ' ' << sz[u] << '\n';
    }
  }
  
  int queryRnk(string &x) {
    int u = 1, ans = 0;
    for(int i = 0; i < x.size(); i++) {
      int tmp = (x[i] == 'o');
      if(!tmp) ans += sz[ch[u][1]];
      u = ch[u][tmp];
    }
    return ans + sz[u];
  }
}tr;

int n, m, k, q, x, y, cnt[30030];
string s[30030], t;

signed main() {
#ifndef DEBUG
  ios::sync_with_stdio(0);
  cin.tie(0), cout.tie(0);
#endif
  cin >> n >> m >> k >> t;
  for(int i = 1; i <= n; i++) {
    cin >> s[i];
    for(int j = 0; j < k; j++) {
      s[i][j] = (s[i][j] == t[j]? 'o' : 'x');
      cnt[i] += (s[i][j] == 'o');
    }
    tr.add(s[i], 1);
  }
  for(cin >> q; q--; ) {
    cin >> x >> y;
    y--;
    tr.add(s[x], -1);
    cnt[x] -= (s[x][y] == 'o');
    s[x][y] = (s[x][y] == 'o'? 'x' : 'o');
    tr.add(s[x], 1);
    cnt[x] += (s[x][y] == 'o');
    cout << (tr.queryRnk(s[x]) <= m && cnt[x]? "Yes" : "No") << '\n';
  }
  return 0;
}
```
::::

---

### 题解 19：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：ACQian（UID 754437）
- 发布时间：2026-09-13 13:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/t5nq6h51

# [ABC475E Quiz Competition: Qualifiers](https://atcoder.jp/contests/abc475/tasks/abc475_e) 题解

## 解题思路

我们优先看到这道题的晋级规则，会发现对于每一道题来说，真正影响结果的只有选手是否回答正确，而不需要关心具体回答的是 `o` 还是 `x`。

所以我们可以先将每个选手的答案转化成一个长度为 $K$ 的 $01$ 串。若第 $i$ 个选手在第 $j$ 道题上的答案与标准答案相同，就令 $s_{i,j}=1$，否则令 $s_{i,j}=0$。这样，每次修改答案就对应着将这个串中的某一位翻转。

接下来考虑如何模拟晋级的过程。假设当前已经有 $q$ 个人晋级，在尚未确定结果的人中，有 $cnt$ 个人答对了当前题目。我们不妨把问题分成两种情况考虑：

- 若 $q+cnt\le M$，说明剩下的名额足够让这些答对的人全部晋级，所以将他们确定为晋级，接下来只需要考虑答错的人。
- 若 $q+cnt>M$，说明这些答对的人无法全部晋级，根据题目规则，答错的人全部淘汰，接下来只需要考虑答对的人。

我们发现，无论是哪一种情况，当前的人都会按照这一位是 $0$ 还是 $1$ 被分成两组，并且只有其中的一组会继续参与后面的判断。

这样也就说明了，**在处理下一道题时，所有尚未确定结果的人，其前面几道题的答对、答错情况都是相同的**。对于这样一个按照字符串前缀不断划分的问题，我们就会十分自然地想到使用 Trie。

将所有选手对应的 $01$ 串插入 Trie，每个节点维护经过该节点的字符串数量 $num_u$。

最开始所有人的结果都未确定，对应着 Trie 的根节点。每处理一道题，只需要根据晋级规则选择接下来进入哪个儿子，就可以继续模拟整个过程，而不需要逐个枚举所有选手。

不过，题目并不需要我们求出所有人的晋级结果，而只需要判断本次修改的选手 $i$ 是否晋级。所以在沿着 Trie 向下走的过程中，我们可以顺便判断他的结果。

第一种情况是 $q+cnt\le M$，此时答对当前题目的人全部晋级。如果 $s_{i,j}=1$，那么选手 $i$ 已经晋级，直接返回 `Yes`。
否则，他仍然属于未确定的人，我们令 $q\leftarrow q+cnt$ 并进入当前节点的 $0$ 儿子，继续考虑下一道题。

接下来考虑 $q+cnt>M$ 的情况，此时答错当前题目的人全部淘汰。如果 $s_{i,j}=0$，那么选手 $i$ 已经被淘汰，直接返回 `No`。否则，他仍然属于未确定的人，进入当前节点的 $1$ 儿子继续判断，已经晋级的人数不变。

需要注意的是，如果处理完全部 $K$ 道题后，选手 $i$ 的结果仍然没有确定，根据题目最后一条规则，他也会被淘汰。因此查询结束后应当返回 `No`。

考虑完查询之后，再去考虑修改。每次只有一个选手的答案发生变化，所以我们先沿着原来的字符串，将路径上所有节点的 $num$ 减去 $1$，再翻转对应位置，最后将修改后的字符串重新插入 Trie 即可。

每次删除、插入和查询都只需要经过至多 $K$ 层，因此预处理时间复杂度为 $O(NK)$，每次操作的时间复杂度为 $O(K)$，总时间复杂度为 $O((N+Q)K)$，足够通过这道题。

## 代码
[AC Submission](https://atcoder.jp/contests/abc475/submissions/79232504)
```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn = 3e4 + 10,maxm = 2e7 + 10;
int n,m,k,q,nodes;
int trie[maxm][2],num[maxm];
string t;
string s[maxn];

void update(int i){
	int now = 0;
	num[now] ++;
	for(int j = 0;j < k;j ++){
		int c = s[i][j] - '0';
		if(trie[now][c] == -1)	trie[now][c] = ++ nodes;
		now = trie[now][c];
		num[now] ++;
	}
}

void erase(int i){
	int now = 0;
	num[now] --;
	for(int j = 0;j < k;j ++){
		now = trie[now][s[i][j] - '0'];
		num[now] --;
	}
}

bool query(int i){
	int now = 0,qualified = 0;
	for(int j = 0;j < k;j ++){
		if(now == -1)	break;
		int right_node = trie[now][1];
		int right_cnt = (right_node == -1) ? 0 : num[right_node];
		if(qualified + right_cnt <= m){
			if(s[i][j] == '1')	return true;
			qualified += right_cnt;
			now = trie[now][0];
		}else{
			if(s[i][j] == '0')	return false;
			now = trie[now][1];
		}
	}
	return false;
}

int main(){
	memset(trie,-1,sizeof(trie));
	cin >> n >> m >> k;
	cin >> t;
	for(int i = 1;i <= n;i ++){
		for(int j = 0;j < k;j ++){
			char c;
			cin >> c;
			if(c == t[j])	s[i] += '1';
			else	s[i] += '0';
		}
		update(i);
	}
	cin >> q;
	while(q --){
		int i,j;
		cin >> i >> j;
		j --;
		erase(i);
		if(s[i][j] == '0')	s[i][j] = '1';
		else	s[i][j] = '0';
		update(i);
		if(query(i))	cout << "Yes\n";
		else	cout << "No\n";
	}
	return 0;
}
```

---

### 题解 20：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：EzSun（UID 1020531）
- 发布时间：2026-09-13 12:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/sbx10al7

赛时猛打错解 50min 痛失 E。

模拟这个选人的过程，可以发现每次只会往下考虑两个答案其一。什么意思呢？当已晋级人数加上未晋级且通过该题人数不超过 $m$ 时，所有未晋级且通过该题的人都会晋级，同时意味着我们只需要继续考虑未通过该题的人。另一种情况类似，就不展开讨论了。

这引导了我们发现这题与前缀是强关联的，因此可以考虑使用字典树记录每个人的答案。同时对于每一个节点记录与该节点记录的答案相同的人数。每次修改直接暴力增删串，查询在字典树上遍历即可，单次查询复杂度是 $O(k)$ 的。

## Code:
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 3e4 + 7, K = 207;
int n, m, k, q;
string ans, stu[N];
struct Trie{
    int son[N * K][2], tot = 1;
    int sum[N * K];
    void insert(string s){
        int u = 1;
        for(int i = 0; s[i]; i++){
            int &v = son[u][(s[i] == 'o' ? 0 : 1)];
            if(!v) v = ++tot;
            u = v, sum[u]++;
        }
    }
    void del(string s){
        int u = 1;
        for(int i = 0; s[i]; i++){
            u = son[u][(s[i] == 'o' ? 0 : 1)];
            sum[u]--;
        }
    }
    int Query(int x){
        int u = 1, res = 0;
        for(int i = 0; i < k; i++){
            int r = son[u][(ans[i] == 'o' ? 0 : 1)], w = son[u][(ans[i] == 'o' ? 1 : 0)];
            if(res + sum[r] <= m){
                res += sum[r];
                u = w;
                if(stu[x][i] == ans[i]) return true;
            }  
            else{
                u = r;
                if(stu[x][i] != ans[i]) return false;
            }
        }
        return false;
    }
}T;
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin >> n >> m >> k;
    cin >> ans;
    for(int i = 1; i <= n; i++) cin >> stu[i], T.insert(stu[i]);
    cin >> q;
    while(q--){
        int x, y;
        cin >> x >> y;
        y--;
        T.del(stu[x]);
        stu[x][y] = (stu[x][y] == 'o' ? 'x' : 'o');
        T.insert(stu[x]);
        if(T.Query(x)) printf("Yes\n");
        else printf("No\n");
    }
    return 0;
}
```

---

### 题解 21：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：Chegada_（UID 1837172）
- 发布时间：2026-09-13 06:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rjzha07m

## Solution


题目大意是进行一场模拟选拔赛：有 $N$ 个参加者和 $K$ 道二择一题目，通过标准答案 $T$ 将每个参加者的回答转化为对错序列。选拔过程按题号 $k = 1, 2, \dots, K$ 进行：如果当前未确定者中第 $k$ 题答对的人数加上已通过人数不超过 $M$，则这批答对的人全部通过；否则，这批答对的人保持未确定，而答错的人全部淘汰。最后未确定者全部淘汰。现有 $Q$ 个修改回答的查询，每次修改后需判断指定参加者是否能通过预选。

我们可以用**字典树**来模拟和维护这一过程：
- 将每个参加者的回答与标准答案 $T$ 比较，如果不一致记为 $1$，一致记为 $0$。这样每个参加者对应一个长度为 $K$ 的 $01$ 序列。
- 将所有参加者的 $01$ 序列插入到一棵字典树中。树中每个节点记录了经过该节点的未淘汰参加者总数。
- 每次查询时，先在字典树中删除旧序列、插入修改后的新序列。判断某个人是否能通过，只需从根节点顺着该参加者的回答路径往下走：
  - 如果在某一步遇到他回答正确，且当前分支下的总人数不超过剩余名额，则他可以直接通过。
  - 如果他回答错误，则说明正确的分支被优先通过了，我们需要扣减名额，然后继续向右子树搜索。

## 复杂度
* **时间复杂度**：$\mathcal{O}((N + Q) K)$。
* **空间复杂度**：$\mathcal{O}(N K)$。

---

### 题解 22：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：hanyu0722（UID 937522）
- 发布时间：2026-09-13 10:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/12be3098

如果通过的人数加上这一轮答对的人数仍没超过 $M$，直接把这一轮答对的人全都通过。这意味着后面仅需要考虑这一轮没通过的人。

否则，让这一轮答错的人全都不通过。这意味着后面仅需要考虑这一轮通过的人。

因此，考虑用 01-trie 解决。

建树：对于每一个 $S$，判断它的每一位是否与 $T$ 一样，一样则为 `1` 表示这个问题答对了，否则为 `0`。对于这个新序列建树即可。

修改：先把旧的 $S$ 撤销，再插入更新后的 $S$。

查询：一开始已经提过，按照该方案去查询即可。具体地，如果需要查询的人应当通过或应当不通过，直接返回其状态。否则一直继续，直到判断出来或已经到了最后一轮。

这样说可能还是不太明确，更具体的实现请看代码。

::::info[代码]
```cpp
#include <bits/stdc++.h>
#define N 16000005
using namespace std;
int n,m,k,q;
string s,t;
int a[30005][205],tr[N][2],v[N],cnt=1;
void update(int x,int d){
	int p=1;
	for (int i=1;i<=k;i++){
		int u=a[x][i];
		if (!tr[p][u]) tr[p][u]=++cnt;
		p=tr[p][u];
		v[p]+=d;
	}
}
int query(int x){
	int p=1,sum=0;
	for (int i=1;i<=k;i++){
		if (sum+v[tr[p][1]]<=m){
			sum+=v[tr[p][1]],p=tr[p][0];
			if (a[x][i]) return 1;
		}
		else{
			p=tr[p][1];
			if (!a[x][i]) return 0;
		}
		if (!p) break;
	}
	return 0;
} 
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	 
	cin>>n>>m>>k>>t;
	for (int i=1;i<=n;i++){
		cin>>s;
		for (int j=1;j<=k;j++) a[i][j]=(s[j-1]==t[j-1]);
		update(i,1);
	}
	cin>>q;
	for (int i=1;i<=q;i++){
		int x,y;
		cin>>x>>y;
		update(x,-1);
		a[x][y]=!a[x][y];
		update(x,1);
		cout<<(query(x)?"Yes":"No")<<"\n";
	}
	return 0;
}
```

::::

---

### 题解 23：AT_abc475_e

- 作者：jojo222（UID 1046434）
- 发布时间：2026-09-13 10:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zugvf5xx

观察筛选的过程：看第一题的回答，确定一半人的入选情况，剩下的人再看第二题……这很像树链的遍历。

把每个人的答案抽象成一个二进制串，如果回答正确则是 $1$，否则是 $0$。将这些二进制串建成字典树，修改时删原来的链，增加新的链。

筛选过程需要查询回答正确的人数，这也是子树大小。

时间复杂度 $O((N+Q)K)$。

```cpp
int n, m, k, q, x, y, tot;
bool vis[34n][205];
string s, t;
struct node
{
	int siz, s[2];
} tr[126n];
void ins(int x)
{
	int p = 0;
	rps(i, 0, k)
	{
		if(!tr[p].s[vis[x][i]])
			tr[p].s[vis[x][i]] = ++tot;
		p = tr[p].s[vis[x][i]], tr[p].siz++;
	}
}
void del(int x)
{
	int p = 0;
	rps(i, 0, k)
		p = tr[p].s[vis[x][i]], tr[p].siz--;
}
signed main()
{
	read(n, m, k, t);
	rep(i, 1, n)
	{
		read(s);
		rps(j, 0, k) vis[i][j] = s[j] == t[j];
		ins(i);
	}
	read(q);
	while(q--)
	{
		read(x, y);
		del(x), vis[x][--y] ^= 1, ins(x);
		int p = 0, cnt = 0;
		bool f = 0;
		rps(i, 0, k)
		{
			if(cnt + tr[tr[p].s[1]].siz <= m)
			{
				cnt += tr[tr[p].s[1]].siz;
				p = tr[p].s[0];
				if(vis[x][i]) { f = 1; break; }
			}
			else if(!vis[x][i]) break;
			else p = tr[p].s[1];
		}
		Flag(f);
	}
	return 0;
}
```

---

### 题解 24：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：good163（UID 1236589）
- 发布时间：2026-09-13 10:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lna03oey

注意到题目只关系答对还是答错，于是我们不妨把原本的 `x` 和 `o` 转化成表示答对的 `1` 和表示答错的 `0`，这样我们就可以把原字符串转换成二进制串。

接下来考虑把这些二进制串扔进一棵 trie 树中。这样有什么用呢？因为 trie 树可以维护出拥有相同前缀的字符串的个数，因此它可以方便我们快速求出在某一个状态下答对的人的个数。

接下来就很简单了，我们需要实现 trie 树的插入和删除字符串的操作，然后对每一个节点维护一个值 $sum_i$ 表示经过该节点的字符串的个数。

对于每一个询问，我们先删除原串，然后再反转指定位的值，然后再插入新串。判断过程也很简单，按照题目描述的过程模拟往答对还是答错走并判断是否晋级或不晋级即可。

时间复杂度为 $O(nk+qk)$，可以通过。

代码如下：

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=3e4;
const int K=300;
int n,m,k,q,x,y,sum[N*K+5],to[N*K+5][2],cnt;
char a[K+5],c,b[N+5][K+5];
void insert(string s)
{
	int now=0;sum[now]++;
	for(int i=0;i<k;i++)
	{
		int z=s[i]-'0';
		if(to[now][z]==-1) to[now][z]=++cnt,to[cnt][0]=to[cnt][1]=-1;
		now=to[now][z];sum[now]++;
	}
}
void del(string s)
{
	int now=0;sum[now]--;
	for(int i=0;i<k;i++)
	{
		int z=s[i]-'0';
		now=to[now][z];sum[now]--;
	}
}
bool check(string s)
{
	int now=0,p=m;
	for(int i=0;i<k;i++)
	{
		int z=s[i]-'0',win=((to[now][1]==-1)?(0):(sum[to[now][1]]));
		if(win<=p)
		{
			if(z==1) return 1;
			p-=win;now=to[now][0];
		}
		else
		{
			if(!z) return 0;
			now=to[now][1];
		}
	}
	return 0;
}
void solve()
{
	cin>>n>>m>>k;
	for(int i=0;i<k;i++) cin>>a[i];
	to[0][0]=to[0][1]=-1;
	for(int i=1;i<=n;i++)
	{
		for(int j=0;j<k;j++) cin>>c,b[i][j]=((c==a[j])?('1'):('0'));
		insert(b[i]);
	}
	cin>>q;
	while(q--)
	{
		cin>>x>>y;y--;
		del(b[x]);
		b[x][y]=((b[x][y]=='0')?('1'):('0'));
		insert(b[x]);
		if(check(b[x])) cout<<"Yes\n";
		else cout<<"No\n";
	}
}
int main()
{
    ios::sync_with_stdio(0);
	cin.tie(0);
	int _=1;//cin>>_;
	while(_--) solve();
	return 0;
}

```

---

### 题解 25：题解：AT_abc475_e [ABC475E] Quiz Competition: Qualifiers

- 作者：Unac_Zhou（UID 642011）
- 发布时间：2026-09-13 08:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9qhzo0x1

方便起见，令字符串 $p_i$ 中 $p_{i,j}\leftarrow s_{i,j}\neq t_j$。

考虑筛选过程为将当前考虑的人分成两批，要么左边的人全过，右边继续筛选；要么右边全不过，左边继续筛选。

显然这个左边和右边的结构就是树的左右儿子，而这个树就是字典树。

然后这个晋级的标准就是字典序 $\le p_i$ 的数量 $\le m$。注意如果所有人都是全错要特判。

询问修改暴力即可。查询字典树排名的话，插入的时候如果插入右子树，加上左子树大小，最后加入和这个字符串相同的字符串数量（即最终节点大小）。

---

