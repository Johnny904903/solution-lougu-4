# AT_arc087_c [ARC087E] Prefix-free Game

- 难度：省选/NOI−（difficulty=6）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc087_c

## 题目描述

对于字符串 $s$ 和 $t$，如果 $s$ 不是 $t$ 的前缀，且 $t$ 不是 $s$ 的前缀，则称 $s$ 和 $t$ 是前缀无关（prefix-free）的。

给定一个正整数 $L$。如果字符串集合 $S$ 满足以下条件，则称 $S$ 是一个**良好字符串集合**：

- $S$ 中的每个字符串都是长度在 $1$ 到 $L$ 之间，仅由字符 `0` 和 `1` 组成。
- $S$ 中任意两个不同的字符串组成的对都是前缀无关的。

现在有一个良好字符串集合 $S = \{ s_1, s_2, ..., s_N \}$。Alice 和 Bob 进行如下博弈，Alice 先手：

- 两人轮流操作，每次可以往 $S$ 中添加一个新的字符串，添加后 $S$ 仍需为良好字符串集合。

无法再操作的人判负。如果两人都采取最优策略，请你判断谁将获胜。

## 输入格式

输入以如下格式从标准输入给出。

> $N$ $L$ $s_1$ $s_2$ $...$ $s_N$

## 输出格式

如果 Alice 获胜，输出`Alice`；如果 Bob 获胜，输出`Bob`。

## 样例

### 样例输入 #1

```text
2 2
00
01
```

### 样例输出 #1

```text
Alice
```

### 样例输入 #2

```text
2 2
00
11
```

### 样例输出 #2

```text
Bob
```

### 样例输入 #3

```text
3 3
0
10
110
```

### 样例输出 #3

```text
Alice
```

### 样例输入 #4

```text
2 1
0
1
```

### 样例输出 #4

```text
Bob
```

### 样例输入 #5

```text
1 2
11
```

### 样例输出 #5

```text
Alice
```

### 样例输入 #6

```text
2 3
101
11
```

### 样例输出 #6

```text
Bob
```

## 提示

## 限制

- $1 \leq N \leq 10^5$
- $1 \leq L \leq 10^{18}$
- $s_1, s_2, ..., s_N$ 互不相同。
- $\{ s_1, s_2, ..., s_N \}$ 是良好字符串集合。
- $|s_1| + |s_2| + ... + |s_N| \leq 10^5$

## 样例解释 1

Alice 如果添加 `1`，Bob 就不能再添加任何新的字符串。

## 样例解释 2

初步，Alice 可以添加的有 `01`, `10` 共 $2$ 种。若 Alice 先添加 `01`，则 Bob 添加 `10` 后，Alice 就不能再添加新字符串。反之亦然。

## 样例解释 3

Alice 如果添加 `111`，Bob 就不能再添加任何新字符串。

## 样例解释 4

初步，Alice 已经不能添加任何新字符串。

由 ChatGPT 5 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：ARC087C

- 作者：AsunderSquall（UID 70132）
- 发布时间：2021-07-20 21:04
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/oedu6sl7

**题意**  

有一个 `01` 串集合 $S$，使得里面的任意两个 `01` 串没有前缀关系。现在两个人轮流往里面加 `01` 串，使得操作完之后 $S$ 仍然满足上述关系，先不能操作者输。

**题解**

首先我们建出一个 01-trie，容易发现选择一个字符串之后，它的子树和到根节点的链上的节点都不能再选了。  

仔细观察一下，发现剩下的树实际上是若干个满二叉树，那么我们要求这些满二叉树的 sg 函数。  
对于一棵深度为 $x$ 的满二叉树，大眼观察一下，我们发现：  
- 如果选择根节点，那么操作完后的树没了，即变成先手必败。  
- 如果选择深度为 $1$ 的节点，那么还剩下一棵深度为 $x-1$ 的满二叉树。  
- 如果选择深度为 $2$ 的节点，那么还剩下深度分别为 $x-1$ 和 $x-2$ 的两棵满二叉树。  
- ……  
- 如果选择深度为 $x$ 的节点，那么还剩下深度为 $1,2,3 \cdots x-1$ 的 $x-1$ 棵满二叉树。  

于是我们列出式子：  
$$sg(x)=\mathop{\operatorname{mex}} \limits_{i=1}^x [\mathop{\bigoplus} \limits_{j=i}^{x-1} sg(j)] $$

然后我们稍微手玩一下：  
$sg(0)=0$。   
$sg(1)=\operatorname{mex}\{0\}=1$。  
$sg(2)=\operatorname{mex}\{0,1\}=2$。  
$sg(3)=\operatorname{mex}\{0,2,3\}=1$。  
$sg(4)=\operatorname{mex}\{0,1,3,2\}=4$。  
$sg(5)=\operatorname{mex}\{0,4,5,7,6\}=1$。  
$sg(6)=\operatorname{mex}\{0,1,5,4,6,7\}=2$。    
我们发现，有 $sg(x)=\operatorname{lowbit}(x)$。  
证明可以用归纳法。  

**代码**  
```cpp
#include<bits/stdc++.h>
#define int long long
//#pragma GCC optimize("Ofast")
//#pragma GCC optimize("unroll-loops")
//#pragma GCC target("sse,sse2,sse3,ssse3,sse4,popcnt,abm,mmx,avx,avx2,tune=native")
#define rd(x) x=read()
#define wt(x) write(x)
#define pos(x) (((x)-1)/SZ+1)
using namespace std;
const int N=1e7+5;
const int M=70;
const int SZ=450;
const int mod=998244353;
const int inf=0x3f3f3f3f3f3f3f3f;
int read(){int x=0,f=1;char ch=getchar();while(ch>'9'||ch<'0'){if (ch=='-')f=-1;ch=getchar();}while(ch>='0'&&ch<='9'){x=x*10+ch-'0';ch=getchar();}return x*f;}
void write(int x){if(x<0){putchar('-');x=-x;}if(x>=10)write(x/10);putchar(x%10+'0');}
int ksm(int x,int y=mod-2,int z=mod){int ret=1;while (y){if (y&1) ret=(ret*x)%z;x=(x*x)%z;y>>=1;}return ret;}
int inv[N],fac[N],ifc[N]; 
void Init(int n)
{
    inv[1]=1;for (int i=2;i<=n;i++) inv[i]=inv[mod%i]*(mod-mod/i)%mod;
    fac[0]=1;for (int i=1;i<=n;i++) fac[i]=fac[i-1]*i%mod;
    ifc[0]=1;for (int i=1;i<=n;i++) ifc[i]=ifc[i-1]*inv[i]%mod;
}
int C(int n,int m){if (m<0 || m>n) return 0;return fac[n]*ifc[m]%mod*ifc[n-m]%mod;}
void add(int &x,int y) {x+=y;if (x>=mod) x-=mod;}
int n,k,ans,l,idx=1;
char s[N];
int son[N][2],dep[N],vis[N];
void insert()
{
    k=strlen(s+1);int u=1;
    for (int i=1;i<=k;i++)
    {
        int x=s[i]-'0';
        if (!son[u][0]) son[u][0]=++idx,dep[idx]=dep[u]+1;
        if (!son[u][1]) son[u][1]=++idx,dep[idx]=dep[u]+1;
        u=son[u][x];
        vis[u]=1;
    }
}
int sg(int x){return x&-x;}
signed main()
{
    rd(n);rd(l);vis[1]=1;
    for (int i=1;i<=n;i++) scanf("%s",s+1),insert();
    for (int i=1;i<=idx;i++) if (!vis[i]) ans^=sg(l-dep[i]+1);
    if (ans==0) puts("Bob");else puts("Alice");

}
```

---

### 题解 2：题解：AT_arc087_c [ARC087E] Prefix-free Game

- 作者：Cryn_Frog195（UID 609565）
- 发布时间：2025-02-23 17:18
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/jo3sm69s

本题解做法可推广至其他结论题，无需高级的 `sg` 函数，利好算法小白。
# 题意
给定 $n$ 个 `01` 串的集合和长度 $L$，玩游戏，每次向集合中加入一个长不大于 $L$ 的 `01` 串，要求所有时刻集合内任意两串互不为前缀，无法加入则输掉游戏，问先手或后手谁有必胜策略。
# 1.字典树
通过字典树我们可以找出所有可加入字符串的情况，对于度数为 $1$ 的节点，其没有边的字符处可以加入对应字符串。对于一个位置，如果对应的前缀长为 $x$，可以加入的字符串中长度为 $L$ 的有 $2^{L - x - 1}$ 个，我们若加入一个长为 $y(y > x)$ 的字符串，会形成 $(y - x)$ 组，第 $i$ 组对应 $2^{L - i - x - 1}$ 个长为 $L$ 的串，至此这道题变成了二进制问题。
# 2.结论：两个匹配的大小相同的组各不影响胜负
可以发现，两个匹配相同大小的组是对称的，去掉两组后，可以发现：

1. 如果去掉后当前手必胜时不会动这两组。
2. 如果去掉后当前手必败，那么他如果对任意一组操作，对手可以向另一组做同样操作，仍然无法挽回局面。

# 3.基于结论的状压动规与最终结论
我们可以跟据如上结论设计状压动规，代码如下：


```cpp
#include<cstdio>
#include<iostream>
#include<bitset>
using namespace std;
int dp[(1 << 16)];
int main(){
	dp[0] = 0;
	for(int i = 1; i < (1 << 16); i ++){
		for(int j = 1; j <= 16; j ++){
			if((i >> j - 1) & 1){
				int o = 0;
				for(int k = j; k > 0; k --){
					o = o | (1 << k - 1);
					dp[i] = dp[i] || ((!dp[i ^ o]) & 1);
				}
			}
		}
	}
}
```

状压 `DP` 是 $\operatorname{O}(L^2 2^L)$，无法解决这道题，但是我们对于 $L \le 9$ 的情况打表，由[数据](https://www.luogu.com.cn/paste/exusyvht)知大部分情况下先手胜，我们试图找后手胜的情况。

我们将[后手胜的情况](https://www.luogu.com.cn/paste/3y2bfl5o)抓出来找规律，借助数据思考知，后手有必胜策略当且仅当对任意 $k \ge 0$，大小为 $2 ^ {u2 ^ k - 1}(u >= 1)$ 的组数为偶数，否则先手胜，验证知是否符合条件的情况中符合条件的状态操作后必然不符合条件，而不符合条件的状态能一步操作变成符合条件的情况，且最终失败状态符合条件，故结论正确。

比如对于先手胜的情况 $1,4,16$，我们一步操作：

1. 去掉 $16$。
2. 对于 $2^4$ 的倍数，原先多了 $16$，为奇数，现在变成了偶数，$2^3$ 同理。
3. 对于 $2^2$，变成了奇数，我们改为操作成 $1,4,12,13,14,15$。
4. 对于 $2^1$，也变成了奇数，改为操作变成 $1,4,10,11,12,13,14,15$。
5. $2^0$ 没问题现在变成了符合对手必输的情况。
6. 我们按类似方法构造，可以验证，甚至证明这个结论。

# 证明
失败时所有余下组可以匹配，显然符合条件。

对于符合条件的情况，我们操作时假设加入在字典树中前缀长为 $z$ 的位置处开始为下一位新建节点，长为 $z + x$ 的字符串,则总可以找到 $k$ 使 $2^k | x$ 但 $2^{k + 1} \nmid x$ 得到大小为 $2 ^ {u2 ^ k - 1}(u >= 1)$ 的组的数量变化了 $\frac{x}{2^k}$，这个数量为奇数，故操作后总是不符合条件。

对于不属于条件的情况，假设 $y = \oplus_{\text{大小为} 2 ^ {u2 ^ k - 1}(u >= 1) \text{的组的数量为奇数}} 2 ^ k$，我们找出 $S$ 使得 $\oplus_{s\in S}\{2^{s + 1} - 1\} == y$，其中对于 $a = \max_{s\in S}s,b = \sum_{s\in S,s != a}s$，存在 $2 ^ {u2 ^ a - 1}(u >= 1,2\nmid u)$，通过加入操作变为 $b$ 个大小为 $2 ^ {u2 ^ a - 1 - i}$ 的组即可使操作后情况符合条件。

故符合条件时一步操作后必不符合条件，不符合条件时可以一步到达符合条件的情况，且失败情况符合条件，故结论正确。
# 效率

我们得到了大小不超过 $\sum |s_i|$ 的字典树,统计时考虑对每一个节点 $v$ 空边，当 $2 ^ k|L - len_v$ 时有一组大小 $2 ^ {2 ^ k - 1}$ 的组，暴力处理不会超过 $\log L$ 次，故为 $\operatorname{O}(\sum {|s_i|} \log v)$，可以通过。

# 代码


```cpp
#include<cstdio>
using namespace std;
int n,cst[63],cnt = 1;
long long L;
struct node{
	int len,ch[2];
	node(int l = 0){
		len = l;
		ch[0] = ch[1] = 0;
	}
}nd[100009];
char c[100009];
void add(int u,int v){
	if(c[v] == '\0')
		return;
	bool p = (c[v] - '0');
	if(nd[u].ch[p] == 0)
		nd[u].ch[p] = ++cnt,nd[cnt].len = v + 1;
	add(nd[u].ch[p],v + 1);
}
void srh(int u){//统计时叶子节点生成两个无效相同大小组，可视作额外两个匹配的组，不影响结果，无需特判 
	if(nd[u].ch[0] == 0){
		int cnt = 0;
		long long o = L - nd[u].len;
	//	printf("%d\n",o);
		if(o > 0){
			cst[0] ^= 1;
			while(!(o & 1)){
				o = o >> 1;
				cnt ++;
				cst[cnt] ^= 1;
			}
		}
	}
	else
		srh(nd[u].ch[0]);
	if(nd[u].ch[1] == 0){ 
		int cnt = 0;
		long long o = L - nd[u].len;
		//printf("%d\n",o);
		if(o > 0){
			cst[0] ^= 1;
			while(!(o & 1)){
				o = o >> 1;
				cnt ++;
				cst[cnt] ^= 1;
			}
		}
	}
	else
		srh(nd[u].ch[1]);
}
int main(){
	scanf("%d %lld",&n,&L);
	for(int i = 1; i <= n; i ++){
		scanf(" %s",c);
		add(1,0);
	}
	srh(1);
	bool flg = false;
	for(int i = 0; i < 63; i ++)//结论 
		flg = flg || cst[i];
	if(flg)
		puts("Alice");
	else
		puts("Bob");
} 

```

$60 \sim 70$ 行确实对初学者友好。

---

### 题解 3：ARC087E 题解

- 作者：DaiRuiChen007（UID 539618）
- 发布时间：2024-04-08 23:06
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/fxbc103r

[Problem Link](https://www.luogu.com.cn/problem/AT_arc087_c)

**题目大意**

> 定义一个 01 串集合 $S$ 是好的：
>
> - 所有元素长度在 $[1,m]$ 之间。
> - 对于所有 $s\in S$，$s$ 的所有前缀不属于 $S$。
>
> 给定初始值 $S=S_0$，Alice 和 Bob 轮流往 $S$ 中插入一个字符串，谁不能保持 $S$ 是好的就输了，求赢家。
>
> 数据范围：$L=\sum_{s\in S} |s|\le 10^5,m\le 10^{18}$。

**思路分析**

先建立 Trie 树，那么 Trie 上的点和所有叶子的子树不能选。

那么剩下来的就是一些一度点的空子树，显然这些子树之间的博弈是互不影响的，求出每个子树的 SG 值后异或起来即可。

我们只要求 $sg_n$ 表示深度为 $n$ 的空 Trie 上的博弈的 SG 函数，枚举插入字符串深度得到：
$$
sg_n=\mathrm{mex}\left\{\bigoplus_{k=n-i}^{n-1} sg_k\mid 1\le i\le n\right\}
$$
 打表发现 $sg_n=\mathrm{lowbit}(n)$，可以归纳法证明，直接求值即可。

时间复杂度 $\mathcal O(L)$。

**代码呈现**

```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const int MAXN=1e5+5;
int n,tr[MAXN][2],tot=1; ll m,ans=0;
ll lowbit(ll x) { return x&-x; }
void dfs(int u,int d) {
	if(d==m) return ;
	for(int k:{0,1}) {
		if(tr[u][k]) dfs(tr[u][k],d+1);
		else ans^=lowbit(m-d);
	}
}
signed main() {
	ios::sync_with_stdio(false);
	cin>>n>>m;
	for(int i=1;i<=n;++i) {
		string str; cin>>str; int p=1;
		for(char c:str) {
			if(!tr[p][c-'0']) tr[p][c-'0']=++tot;
			p=tr[p][c-'0'];
		}
	}
	dfs(1,0);
	cout<<(ans?"Alice":"Bob")<<"\n";
	return 0;
}
```

---

### 题解 4：题解 ARC087E 【Prefix-free Game】

- 作者：Leasier（UID 201007）
- 发布时间：2022-11-28 23:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/927z9sg4

首先，注意到这道题中填入新 01 字符串的限制跟前后缀有关，考虑抓出一棵高度为 $l + 1$ 的完全 01-Trie（因为还有根这个表示空字符串的东西）。

现在我们有 01-Trie 上的 $n$ 个**被标记的**节点，分别对应输入的 $n$ 个字符串。

每次我们新添加的字符串要满足什么呢？

- 不在任意一个被标记节点到根的链上。
- 不在任意一个被标记节点的子树内。

每次我们选出这样一个字符串后就在 01-Trie 上**标记**对应节点。

不妨考虑一下对于每个状态，我们可以在 01-Trie 上的哪些位置填字符串？

- 所有到链的路径上没有标记且子树内没有标记的点。

然后你注意到这玩意其实就是 01-Trie 上的若干完全二叉子树！

设 $SG(x)$ 表示深度为 $x$ 的完全 01-Trie 的 SG 值，我们只需要 dfs 一遍求出所有满足条件的子树的 SG 值的异或即可判断谁必胜。

考虑枚举当前选的子树深度，有：$SG(x) = \operatorname{mex}_{i = 1}^x \operatorname{xor}_{j = i}^{x - 1} SG(j)$。

打表可知 $SG(x) = \text{lowbit}(x)$。证明的话可以直接归纳。

然后就做完了。时间复杂度为 $O(\sum |s_i|)$。

代码：
```cpp
#include <stdio.h>
#include <string.h>

typedef long long ll;

typedef struct {
	int nxt[7];
} Node;

int cnt = 1;
char s[100007];
Node tree[100007];

inline void insert(char s[]){
	int len = strlen(&s[1]);
	for (int i = 1, j = 1; i <= len; i++){
		int ch = s[i] - '0';
		if (tree[j].nxt[ch] == 0) tree[j].nxt[ch] = ++cnt;
		j = tree[j].nxt[ch];
	}
}

inline ll lowbit(ll x){
	return x & (-x);
}

ll dfs(int u, ll depth){
	if (depth == 0) return 0;
	if (u == 0) return lowbit(depth);
	return dfs(tree[u].nxt[0], depth - 1) ^ dfs(tree[u].nxt[1], depth - 1);
}

int main(){
	int n;
	ll l;
	scanf("%d %lld", &n, &l);
	for (int i = 1; i <= n; i++){
		scanf("%s", &s[1]);
		insert(s);
	}
	if (dfs(1, l + 1) != 0){
		printf("Alice");
	} else {
		printf("Bob");
	}
	return 0;
}
```

---

### 题解 5：题解 AT3727 【[ARC087C] Prefix-free Game】

- 作者：hater（UID 100114）
- 发布时间：2020-12-19 09:56
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/idpi0irk

看到前缀关系  我们先建一颗字典树 

可以发现 当一个点被选过（代表有一个字符串） 

那么它标记了从它到根的路径 和它的子树 

那么剩下的可以选的字符串 

构成了高度不等的的满二叉树 

而且这些二叉树是互不干扰的 我们可以搬出SG函数 

那么问题就是求树高为$L$ 的二叉树的SG函数 

$ SG(L) = mex { 0 , SG(L-1) , SG(L-1)xorSG(L-2) ....  }  $ 

实际上就是选一个深度为x点 后 会把原树分成$L-1$到$x$的满二叉树各一棵 

打表  ~~抄题解~~ 可发现这个$SG(L)=lowbit(L)$ 

之后就没事了 

```cpp
#include<bits/stdc++.h>  
#define rg register 
#define int long long 
#define i60 long long 
#define fp( i , x , y ) for( rg int i=(x); i<=(y); ++i ) 
#define fq( i , x , y ) for( rg int i=(y); i>=(x); --i )
using namespace std ; 
const int N = 3e5+10 ; 
string s ; i60 ans , L ;  
int tot , ch[N][2] , tg[N] ;  
void ins( ) { 
  int n = s.length() , nw = 1 ; 
  fp( i , 1 , n ) { 
    if( !ch[nw][s[i-1]-'0'] ) ch[nw][s[i-1]-'0'] = ++tot ; 
	nw = ch[nw][s[i-1]-'0'] ;  
  } 
  tg[nw] = 1 ; 
} 
i60 sg( i60 x ) { return x&(-x) ; } 
void dfs( int x , int len ) { 
  if( tg[x] ) return ; 
  if( ch[x][0] ) dfs( ch[x][0] , len+1 ) ; else ans ^= sg( L-len ) ;  
  if( ch[x][1] ) dfs( ch[x][1] , len+1 ) ; else ans ^= sg( L-len ) ;   
} 
signed main( ) { 
  ios::sync_with_stdio(false) ; 
  cin.tie(0) ; 
  int n ; tot = 1 ; 
  cin >> n >> L ; 
  fp( i , 1 , n ) cin >> s , ins( ) ; 
  dfs( 1 , 0 ) ; 
  cout << ( ans ? "Alice" : "Bob" ) << '\n' ;   
  return 0 ; 
} 
  
```

---

### 题解 6：题解：AT_arc087_c [ARC087E] Prefix-free Game

- 作者：mo_mo_yu0_0（UID 1359141）
- 发布时间：2026-12-18 15:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/oc8hjtu2

好题。

字符串的前缀关系问题，我们一般解法是放在字典树上。这里我们使用 01 Trie，每次选点等价于删除根链和子树。

直接对这个字典树 dfs，分出多个满二叉树，题目就是对这些满二叉树操作的答案。于是我们考虑用 SG 函数转成 Nim 游戏，接着在对 SG 求异或和。

考虑一个高度为 $h$ 的满二叉树，我们选择了一个深度为 $d$ 的点。特别的，对于 $d=0$，等价于转移成空集，也就是全部删光。

那么考虑这样操作后转移的子问题，发现分裂为了高度为 $d-h\sim d-1$ 的多棵满二叉树。

也就是有 $SG(n)=\operatorname{mex}_{i=1}^{n-1}(\oplus_{j=i}^{n-1}SG(j))$。也就是所有后缀异或和的 $\operatorname{mex}$。

直接对其打表，$SG(i)=\operatorname{lowbit}(i)$。做完了。

::::info[证明]

这个是不用格雷码的做法。考虑数学归纳，假设对于 $i<n$ 均有 $SG(i)=\operatorname{lowbit}(i)$，我们需要证明 $SG(n)=\operatorname{lowbit}(n)$。

记 $s_i$ 为 $\operatorname{lowbit}$ 的前缀异或和，令 $d=\operatorname{lowbit}(n)$，则需要证明所有后缀异或和中出现过 $0\sim d-1$ 的所有整数，且没有出现过 $d$。

首先有一个性质，任意一段连续正整数中最大的 $\operatorname{lowbit}$ 只会出现一次。否则假设存在两个数的 $\operatorname{lowbit}$ 均为最大值 $2^k$，那么它们之间一定存在一个 $2^{k+1}$ 的倍数，矛盾。

因此任意非空区间的异或和均不为 $0$，因为最高位无法被抵消，故所有 $s_i$ 两两不同。

若存在 $0\leq i<n$ 使得 $s_{n-1}\oplus s_i=d$，则 $s_i=s_{n-1}\oplus d=s_n$，矛盾。

再考虑 $i\in[n-d,n-1]$，由于 $(n-d,n)$ 中所有数的 $\operatorname{lowbit}$ 均小于 $d$，且 $d$ 是 $2$ 的整数次幂，故 $s_{n-1}\oplus s_i<d$。

又因为 $s_i$ 两两不同，所以这 $d$ 个异或和恰好构成了 $0\sim d-1$ 的一个排列。

故 $SG(n)=\operatorname{mex}\{s_{n-1}\oplus s_i\mid 0\leq i<n\}=d$，归纳成立。

::::

```c++
#include<bits/stdc++.h>
#define int long long
#define O(x) cout<<#x<<"="<<x<<'\n'
using namespace std;

namespace Firefly{

	int SG(int x){
		return x&-x;
	}
	int newp=1;
	const int N=1e6+10;
	int ch[N][2];
	bool isEnd[N];
	int n,L,ans;
	void insert(string str){
		int u=1;
		for(char c:str){
			int x=c-'0';
			if(!ch[u][x])ch[u][x]=++newp;
			u=ch[u][x];
		}isEnd[u]=1;
	}
	void dfs(int u,int d){
		if(isEnd[u])return;
		for(int x=0;x<2;x++){
			if(ch[u][x])dfs(ch[u][x],d+1);
			else ans^=SG(L-d);
		}
	}

	void firefly(){
		cin>>n>>L;
		for(int i=1;i<=n;i++){
			string str;
			cin>>str;
			insert(str);
		}
		dfs(1,0);
		cout<<(ans?"Alice\n":"Bob\n");
	}
}

signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);

	Firefly::firefly();
	return 0;
}
```

---

### 题解 7：题解：AT_arc087_c [ARC087E] Prefix-free Game

- 作者：wjx_awa（UID 1863611）
- 发布时间：2026-12-17 20:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/o0hjkz0w

我们考虑把所有的串放到 0-1 Trie 上面做（利用前缀包含的树形结构）。由于题目要求良好集合必须“前缀无关”，所以当前 Trie 上已有的所有节点及其子树节点、祖先节点都不能再添加了。

于是我们可以在 Trie 树上悬挂新节点的位置长成这样：
![](https://cdn.luogu.com.cn/upload/image_hosting/zd1xf25x.webp)

所有红色的子树都是完全未被触碰的满二叉树。由于在某棵子树内部选点，绝不会影响到其它未触碰的子树，因此各个红色的满二叉树是彼此独立的子游戏。

根据 SG 定理，整个游戏的 SG 值就是所有未被触碰的满二叉树的 SG 值的异或和。

对于一个高度为 $h$ 的满二叉树，选择一个深度为 $i$ 层的节点后，路径每一层未选择的分支留下了高度分别为 $h - 1, h - 2, \dots, h - i + 1$ 的独立满二叉树。特别地，选择根节点（$i=1$）时不留任何子树，异或和为 $0$。于是：
$$
SG(h) = \operatorname{mex}_{i = 1}^h \Big( \bigoplus_{k = h - i + 1}^{h - 1} SG(k) \Big)
$$

据此我们可以写一个打表程序：
:::success[]{open}
```cpp
#include<bits/stdc++.h>
using namespace std;
int g[65];
signed main(){
	for (int h = 1;h <= 64;++h){
		set <int> s;
		int x = 0;
		s.emplace(0);
		for (int i = 2;i <= h;++i){
			x ^= g[h - i + 1];
			s.emplace(x);
		}
		int mex = 0;
		while (s.count(mex)) ++mex;
		g[h] = mex;
		cout << h << ' ' << g[h] << '\n';
	}
}
```
:::

输出的前几项如下：
| $h$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| $SG(h)$ | 1 | 2 | 1 | 4 | 1 | 2 | 1 | 8 |

观察可得：
$$SG(h) = \operatorname{lowbit}(h) = h \ \& \ (-h)$$

在 Trie 树上，如果一个节点只有一个子节点（`cnt == 1`），说明它的另一个分支是一整棵完全未被触碰的满二叉树，深度从 $dep[u] + 1$ 延伸到 $L$，高度恰好为 $h = L - dep[u]$。遍历整棵 Trie 将所有这样的高度的 $\operatorname{lowbit}$ 异或起来即可。

:::success[]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,L,tot,ch[100005][2],dep[100005];
signed main(){
	cin >> n >> L;
	for (int i = 1;i <= n;++i){
		string s; cin >> s;
		int cur = 0;
		for (auto c : s){
			int x = c - '0';
			if (!ch[cur][x]){
				ch[cur][x] = ++tot;
				dep[tot] = dep[cur] + 1;
			}
			cur = ch[cur][x];
		}
	}
	int ans = 0;
	for (int i = 0;i <= tot;++i){
		int cnt = (ch[i][0] > 0) + (ch[i][1] > 0);
		if (cnt == 1){
			int h = L - dep[i];
			ans ^= h & -h;
		}
	}
	cout << (ans ? "Alice" : "Bob");
}
```
:::

---

### 数学证明

首先将转移式整理：
$$
SG(h) = \operatorname{mex} \bigg( \{0\} \cup \Big\{ \bigoplus_{i = 1}^d SG(h - i) \;\Big|\; 1 \le d < h \Big\} \bigg)
$$
为了化简区间异或和，定义前缀异或和：
$$
P(n) = \bigoplus_{i = 1}^n SG(i) \quad (P(0) = 0)
$$
那么对于任意的 $1 \le d \le h - 1$，后继状态的异或和均可表示为：
$$
\bigoplus_{i = 1}^d SG(h - i) = P(h - 1) \oplus P(h - 1 - d)
$$
令 $x = h - 1 - d$。当 $d$ 遍历 $1 \le d \le h-1$ 时，$x$ 遍历 $0 \le x \le h - 2$；当 $x = h - 1$ 时值为 $0$，对应于选根节点的后继。

因此，转移集合可以统一表示为：
$$
S(h) = \{ P(h - 1) \oplus P(x) \mid 0 \le x \le h - 1 \}
$$
$$
SG(h) = \operatorname{mex}(S(h))
$$
我们需要证明的核心命题为：
$$
SG(n) = \operatorname{lowbit}(n) = 2^{v_2(n)}
$$
$$
P(n) = \operatorname{Gray}(n) = n \oplus \lfloor n / 2 \rfloor
$$
其中 $v_2(n)$ 表示 $n$ 二进制下末尾 $0$ 的个数（最低位 $1$ 所在的位）。

使用数学归纳法。假设对于所有 $m < h$ 命题均成立，即 $P(m) = \operatorname{Gray}(m)$。记 $k = v_2(h)$，我们要证明 $SG(h) = \operatorname{mex}(S(h)) = 2^k$。
根据 $\operatorname{mex}$ 的定义，需证明：
1. $\{0, 1, 2, \dots, 2^{k}-1\} \subseteq S(h)$；
2. $2^k \notin S(h)$。

#### 1. 证明 $\{0, 1, 2, \dots, 2^{k}-1\} \subseteq S(h)$
将 $h$ 写作 $(2m + 1)2^k = m \cdot 2^{k + 1} + 2^k$。
考虑区间 $[h - 2^k, h - 1]$ 内的整数 $x$：
- 该区间的范围为 $[m \cdot 2^{k + 1}, \; m \cdot 2^{k + 1} + 2^k - 1]$，长度恰好为 $2^k$。
- 该区间内所有数在其二进制表示中，第 $k$ 位及更高位完全相同。
- 由格雷码性质 $\operatorname{Gray}(x)_i = x_i \oplus x_{i+1}$，区间内所有数的格雷码在第 $k$ 位及更高位也全部相同。
- 于是对于区间内任意两数 $x_1, x_2$，$\operatorname{Gray}(x_1) \oplus \operatorname{Gray}(x_2)$ 的高位（$\ge k$ 位）恒为 $0$。
- 又因为格雷码在任意一个对齐的长度为 $2^k$ 的区间上，其低 $k$ 位构成 $\{0, 1, \dots, 2^k - 1\}$ 的双射。
- 基准数 $h-1$ 本身就在该区间内，因此当 $x$ 遍历 $[h - 2^k, h - 1]$ 时，$\operatorname{Gray}(h - 1) \oplus \operatorname{Gray}(x)$ 恰好不漏地取遍 $\{0, 1, 2, \dots, 2^k - 1\}$。

#### 2. 证明 $2^k \notin S(h)$
用反证法。假设存在某个 $x \in [0, h - 1]$ 满足：
$$
\operatorname{Gray}(h - 1) \oplus \operatorname{Gray}(x) = 2^k
$$
这意味着 $\operatorname{Gray}(x)$ 与 $\operatorname{Gray}(h - 1)$ 仅在第 $k$ 位上不同。

格雷码在模 $2$ 域上为可逆线性变换，由 $G_i = y_i \oplus y_{i+1}$ 可得反解公式（后缀异或和）：
$$
y_j = \bigoplus_{i \ge j} G_i
$$
若仅有 $G_k$ 被翻转，由反解公式可知：
- 对于任意 $j > k$：求和项中不包含 $G_k$，所以高位不变，即 $x_j = (h - 1)_j$；
- 对于任意 $j \le k$：求和项中包含且仅包含一个翻转的 $G_k$，所以低位全部翻转，即 $x_j = (h - 1)_j \oplus 1$。

观察 $h - 1 = m \cdot 2^{k + 1} + 2^k - 1$ 的低 $k+1$ 位：
- 其第 $k$ 位为 $0$，第 $0 \sim k-1$ 位全为 $1$。

将低 $k+1$ 位全部翻转后：
- 第 $k$ 位变为 $1$，第 $0 \sim k-1$ 位全变为 $0$。
- 结合高位与 $h - 1$ 保持一致，可得解为：

$$
x = m \cdot 2^{k + 1} + 2^k = h
$$

但这与定义域 $x \in [0, h - 1]$ 产生矛盾。

故满足条件的 $x$ 不存在，即 $2^k \notin S(h)$。

---

结合以上两点，$\operatorname{mex}(S(h)) = 2^k = \operatorname{lowbit}(h)$。

进而 $P(h) = P(h-1) \oplus \operatorname{lowbit}(h) = \operatorname{Gray}(h)$，归纳成立，定理得证。 $\blacksquare$

---

### 题解 8：题解：AT_arc087_c [ARC087E] Prefix-free Game

- 作者：__ycx2010__（UID 819929）
- 发布时间：2024-09-16 01:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mrqbgkoh

### 题目描述

对于两个字符串 $s, t$ , 如果 $s$ 不是 $t$ 的前缀且 $t$ 不是 $s$ 的前缀，则称他们是 prefix-free 的。

给定一个正整数 $L$，如果一个字符串集合 $S$ 符合下列条件，则我们称它为 good string set：

- $S$ 中的每个字符串的长度都在 $1$ 和 $L$ 之间（包括），并且只包含字符 $0$ 和 $1$；
- $S$ 中的每两个的字符串都是 prefix-free 的。

我们有一个 good string set $S = \{s_1, s_2, \cdots , s_n\}$，Alice 和 Bob 在玩一个游戏，他们轮流向 $S$ 中添加一个新字符串，并使 $S$ 仍是 good string set。

无法进行这个操作的人输掉游戏，假设二人都按最优策略进行游戏，求谁会赢。

$1 \leq N \leq 10^5，1 \leq L \leq 10^{18}，\sum |s| \leq 10^5$。

### 思路

我们将操作转化到 trie 树上，每次新加入一个串 $s$，在 trie 树上位于节点 $u$，那么 $u$ 的祖先节点以及子树内节点都会被删除。

容易发现不管怎样，删完后得到的都是一堆完全二叉树，这启发我们使用 $SG$ 函数找规律。

设 $SG(i)$ 表示对于一棵高为 $i$ 的完全二叉树的 $SG$ 函数，其中高为 $i$ 表示根节点到任意叶子节点的简单路径上有 $i$ 个点（注意：你可以选择根节点然后删完整棵树）。

计算 $SG(i)$ 的方法是枚举第一步策略，假设第一步在第 $j$ 层（$1\leq j\leq i$），那么得到的就是 $\bigoplus_{k=1}^{j-1} SG(i-k)$。

- $SG(0)=0$；   
- $SG(1)=\operatorname{mex}\{0\}=1$；
- $SG(2)=\operatorname{mex}\{0,1\}=2$； 
- $SG(3)=\operatorname{mex}\{0,2,3\}=1$；
- $SG(4)=\operatorname{mex}\{0,1,3,2\}=4$；
- $SG(5)=\operatorname{mex}\{0,4,5,7,6\}=1$；
- $SG(6)=\operatorname{mex}\{0,1,5,4,6,7\}=2$；

发现 $SG(i) = \operatorname{lowbit}(i)$。

### 代码

```cpp
#include <bits/stdc++.h>
using namespace std;

const int N = 100010;
long long L, ans;
int trie[N][2], mark[N], tot = 1;

long long lowbit(long long x) {
	return x & -x;
}

void dfs(int x, int dep) {
	if (mark[x]) return;
	if (!x) {
		ans ^= lowbit(L - dep + 1);
		return;
	}
	dfs(trie[x][0], dep + 1);
	dfs(trie[x][1], dep + 1);
}

int main() {
	int n;
	scanf("%d%lld", &n, &L);
	for (int i = 1; i <= n; i ++ ) {
		string s;
		cin >> s;
		int p = 1;
		for (int j = 0; j < s.size(); j ++ ) {
			int c = s[j] - 48;
			if (!trie[p][c]) trie[p][c] = ++ tot;
			p = trie[p][c];
		}
		mark[p] = 1;
	}
	dfs(1, 0);
	puts(ans > 0 ? "Alice" : "Bob");
	return 0;
}
```

---

