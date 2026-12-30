# AT_arc081_c [ARC081E] Don't Be a Subsequence

- 难度：提高+/省选−（difficulty=5）
- 标签：有限状态自动机
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc081_c

## 题目描述

对于一个字符串 $S$，将其组成的字符去除 $0$ 个或多个，并按原顺序排列剩下的字符，可以得到的字符串被称为 $S$ 的子序列。例如，`arc`、`artistic` 以及（空字符串）都是 `artistic` 的子序列，但是 `abc` 和 `ci` 不是 `artistic` 的子序列。

现在，给定一个仅由小写英文字母组成的字符串 $A$。请你在所有不是 $A$ 的子序列的小写英文字母字符串中，找到最短的一个。如果有多个，请在这些字符串中字典序最小的那一个输出。

## 输入格式

输入格式如下，通过标准输入给出。

> $A$

## 输出格式

请输出所有不是 $A$ 的子序列的最短小写英文字母字符串中字典序最小的一个。

## 样例

### 样例输入 #1

```text
atcoderregularcontest
```

### 样例输出 #1

```text
b
```

### 样例输入 #2

```text
abcdefghijklmnopqrstuvwxyz
```

### 样例输出 #2

```text
aa
```

### 样例输入 #3

```text
frqnvhydscshfcgdemurlfrutcpzhopfotpifgepnqjxupnskapziurswqazdwnwbgdhyktfyhqqxpoidfhjdakoxraiedxskywuepzfniuyskxiyjpjlxuqnfgmnjcvtlpnclfkpervxmdbvrbrdn
```

### 样例输出 #3

```text
aca
```

## 提示

## 限制条件

- $1 \leq |A| \leq 2 \times 10^5$
- $A$ 只包含小写英文字母。

## 样例解释 1

字符串 `atcoderregularcontest` 包含了 `a` 作为子序列，但没有包含 `b` 作为子序列。

由 ChatGPT 5 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：ARC081E

- 作者：zjc5（UID 671258）
- 发布时间：2023-09-24 16:34
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/5h374sa5

[题目链接](https://www.luogu.com.cn/problem/AT_arc081_c)

**思路：**

先定义一个数组 $nxt_{i,j}$，表示从 $i$ 开始字符 $j$ 第一次出现的位置。

接着进行 bfs，扫到的第一个 $nxt_{i,j}=0$ 就是第一个未出现的字符串。

在 bfs 时需要记录每个位置的上一个，找到答案时倒序输出即可（记得判重）。

总时间复杂度 $O(n)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 200010;
char ch[N], ans[N];
int n, nxt[N][26], pre[N], cnt;
bool vs[N];
int main() {
	cin >> (ch + 1);
	n = strlen(ch + 1);
	for (int i = n; i; i--) {
		for (int j = 0; j < 26; j++)
			nxt[i][j] = nxt[i + 1][j];
		nxt[i][ch[i] - 'a'] = i;
	}//预处理
	queue<int>q;
	vs[0] = 1;
	q.push(0);
	while (!q.empty()) {
		int x = q.front();
		q.pop();
		for (int i = 0; i < 26; i++) {
			int t = nxt[x + 1][i];
			if (!t) {//第一个未被找到的字符串
				ans[++cnt] = 'a' + i;
				while (x) {
					ans[++cnt] = ch[x];
					x = pre[x];
				}
				for (int i = cnt; i; i--)
					cout << ans[i];
				return 0;
			} else if (vs[t])
				continue;
			pre[t] = x, vs[t] = 1;
			q.push(t);
		}
	}
	return 0;
}

```

---

### 题解 2：题解 AT2698 【[ARC081C] Don't Be a Subsequence】

- 作者：C　C　A（UID 78645）
- 发布时间：2020-11-29 16:55
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/lw740xhh

$$\huge\rm [ARC081C]Don't~Be~a~Subsequence$$

$$\large\text{——}~The~~Solution~~Written~~by~~CCA~\text{——}$$

---

$$\LARGE\mathcal{Description}$$

$\quad$给定一个仅包含小写英文字母的字符串 $S$，求一个字符串 $T$，满足 $T$ 不为 $S$ 的**子序列** ，输出在长度最小的情况下，字典序最小的 $T$ 。

$\quad |S|\leqslant 2\times 10^5$

---

$$\LARGE\mathcal{Solution}$$

$\quad$记 $Next_{i,j}$ 为，在 $S$ 的**子串** $S_{i,|S|}$ 中，满足 $S_i=j$ 的最小的 $i$ 。

$\quad$记 $dp_i$ 为，$S$ 的**子串** $S_{i,|S|}$ 的答案的长度，即 $|T_{i,|S|}|$ 。

$\quad$ $Next$ 的值可以倒序枚举，在 $\mathcal{O}[(26)N]$ 的时间复杂度内求出 。

$\quad$关于 $dp$ 的值，考虑倒序枚举每一位 $i$ 的答案 $dp_i$ 的**第一个字符 $c$** ，$dp_{Next_{i,c}+1}$ 在 $S_{Next_{i,c}+1,|S|}$ 内**肯定不会发生冲突**，而 $S_{i,Next_{i,c}}$ 中**只有一个 $c$** ，所以 $c+dp_{Next_{i,c}+1}$ **肯定可以作为** $S_{i,|S|}$ 的答案，所以 $:$

$$\large dp_i=min\{dp_{Next_{i,c}+1}+1\}$$

$\quad dp$ 的值也可以在$\mathcal{O}[(26)N]$ 的时间复杂度内计算出来 。

$\quad$输出答案时只需要对于每个**在答案转移路径上的 $i$** 找到令 $c$ 最小的，满足 $dp_i=dp_{Next_{i,c}+1}+1$ 的 $c$ 即可。

$\quad$至此，本题完成，总时间复杂度为 $\mathcal{O}(N)$ 。

---

$$\LARGE\mathcal{Code}$$

```cpp
#include<bits/stdc++.h>
using namespace std;

const int N = 2e5 + 10;
const int K = 30;

int n, Next[N][K], dp[N];
char s[N];

int main () {

    scanf("%s", s + 1), n = strlen(s + 1);

    for (int i = n; i >= 1; i--)
        for (int j = 0; j < 26; j++)
            Next[i][j] = (s[i] == j + 'a') ? i : Next[i + 1][j];

    memset(dp, 0x7f, sizeof(dp));
    for (int i = n; i >= 1; i--)
        for (int j = 0; j < 26; j++)
            if (!Next[i][j]) { dp[i] = 1; break; }
            else dp[i] = min(dp[i], dp[Next[i][j] + 1] + 1);

    int ans = dp[1], now = 1;
    while (--ans)
        for (int i = 0; i < 26; i++)
            if (dp[now] == dp[Next[now][i] + 1] + 1) {
                putchar(i + 'a'), now = Next[now][i] + 1; break;
            }
    for (int i = 0; i < 26; i++)
        if (!Next[now][i]) return putchar(i + 'a'), 0;

}
```

---

### 题解 3：题解 [ARC081E] Don't Be a Subsequence

- 作者：cjh20090318（UID 577880）
- 发布时间：2024-10-10 15:44
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/5r5eebpt

子序列自动机是什么？广搜又是什么？

这不是一个很显然的动态规划吗。

## 题意

参见[题意翻译](https://www.luogu.com.cn/problem/AT_arc081_c)。

## 分析

设 $f_i$ 表示以 $A_i$ 开头的子序列不在 $A_{i \sim \vert A \vert}$ 中出现的最小长度，$g_i$ 表示上一个决策点。

设字符 $x$ 第一次出现的位置为 $p_x$，那么 $f_i = 1 + \min\limits_{x} f_{p_x}$。

具体实现是容易的，详见代码，时间复杂度 $O(\vert A \vert)$。

## 代码

```cpp
//the code is from chenjh
#include<cstdio>
#include<cstring>
#define MAXN 200035
using namespace std;
char s[MAXN];
int n,f[26],g[MAXN],p[26];
int main(){
	scanf("%s",s+1),n=strlen(s+1);
	for(int x=0;x<26;x++) s[p[x]=++n]=x+'a';//为了减少特判，在字符串最后人为添加 26 个字母。
	for(int i=n-26;i>=0;--i){
		g[i]=*p;//默认后继决策点为 a。
		for(int x=1;x<26;x++)if(f[x]<f[s[g[i]]-'a']) g[i]=p[x];//枚举第后继决策点，如果答案更小就更新。
		i&&(f[s[i]-'a']=f[s[g[i]]-'a']+1,p[s[i]-'a']=i);//转移并更新字符出现的第一个位置。
	}
	for(int x=*g;x;x=g[x]) putchar(s[x]);//从前往后依次输出。
	return 0;
}
```

---

### 题解 4：[题解] AT2698 [ARC081C] Don't Be a Subsequence

- 作者：UltiMadow（UID 65681）
- 发布时间：2021-04-27 13:03
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/i8kwc6he

所以这题为啥要 dp 啊（

把字符串的字序列自动机建出来，然后在自序列自动机上按照字典序跑一遍 bfs，遇到一个空转移就代表是最小的非子序列，直接输出答案

时间复杂度 $\mathcal O(n)$，带一个 26 的常数

code:
```cpp
#include<bits/stdc++.h>
#define MAXN 200010
#define pii pair<int,int>
#define fi first
#define se second
#define mp make_pair
using namespace std;
int n;
char c[MAXN];
int ch[MAXN][26],last[26],rt;
void extend(char *s){
	int len=strlen(s+1);rt=200005;
	for(int i=len;i;i--){
		memcpy(ch[i],last,sizeof(last));
		last[s[i]-'a']=i;
	}memcpy(ch[rt],last,sizeof(last));
}
bool vis[MAXN];int pre[MAXN],tr[MAXN];
char ans[MAXN];int tp;
queue<int>Q;
void bfs(){
	pre[rt]=0;tr[rt]=0;
	Q.push(rt);
	while(!Q.empty()){
		int u=Q.front();Q.pop();
		for(int i=0;i<26;i++){
			int v=ch[u][i];
			if(!v){
				pre[v]=u;tr[v]=i;
				int p=v;
				while(p!=rt){
					ans[++tp]=tr[p]+'a';
					p=pre[p];
				}
				while(tp)printf("%c",ans[tp]),tp--;
				exit(0);
			}if(vis[v])continue;
			vis[v]=1;pre[v]=u;tr[v]=i;
			Q.push(v);
		}
	}
}
int main(){
	scanf("%s",c+1);n=strlen(c+1);
	extend(c);bfs();
	return 0;
}
```

---

### 题解 5：题解 AT2698 【[ARC081C] Don't Be a Subsequence】

- 作者：FjswYuzu（UID 184977）
- 发布时间：2020-06-05 13:49
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/rbtcv17p

后文的 $\operatorname{suf}(s,x)$ 即为 $s$ 的前缀，长度为 $x$。

---

题目要求的东西显然可以分为最短字符串的长度和返回去求这个字符串。所以我们分开进行。

观察数据范围，盲猜需要一个 $O(|A|)$ 的方法。设字符串 $n=|A|$，考虑定义 $dp_i$ 为 $\operatorname{suf}(a,i)$ 的答案。最终的答案就是 $dp_n$。

如何去求这个 $dp$ 呢？如果往后暴力寻找应该是 $O(n^2)$ 的，考虑优化这个过程，发现问题出在我们求 $dp_i$ 时，对于这个字符 $p$，我们要求这个字符 $p$ 在 $i$ 之后第一次出现的最左边的位置 $r$。因为整个字符串不变，所以只需要每次复制处理一遍就行了。定义 $suf_{i,j}$ 为字母 $j$ 在位置 $i$ 后出现的第一次的位置，我们只需要用 $O(26n)$ 就能够处理出来了。

返回到求 $dp$ 的过程。过程异常的简单。有下面的 $dp$ 式：

$$dp_i=\min\{dp_{suf_{i,j}+1}+1\}$$

简单循环即可。

求字典序最小，正序循环找到最小的字母 $p$ 使得 $dp_i=dp_{suf_{i,p}}+1$，输出这个 $p$，再确定这个位置，更新并进行下一次寻找。

```cpp
#include <cstdio>
using namespace std;
char s[200005];
int dp[200005],suf[200005][28];
int main(){
	scanf("%s",s);
	int len=strlen(s);
	for(int i=0;i<=25;++i)	suf[len][i]=len;
	dp[len]=1;
	for(int i=len-1;~i;--i)
	{
		for(int j=0;j<=25;++j)	suf[i][j]=suf[i+1][j];
		suf[i][s[i]-'a']=i;
		dp[i]=len+1;
		for(int j=0;j<=25;++j)	dp[i]=min(dp[i],dp[suf[i][j]+1]+1);
	}
	int ans=dp[0],Last=0;
	for(int i=1;i<=ans;++i)
	{
		for(int j=0;j<=25;++j)
		{
			if(dp[suf[Last][j]+1]+1==dp[Last])
			{
				putchar('a'+j);
				Last=suf[Last][j]+1;
				break;
			}
		}
	}
	putchar('\n');
	return 0;
}
```

---

### 题解 6：题解：AT_arc081_c [ARC081E] Don't Be a Subsequence

- 作者：Ado_qwq（UID 2122762）
- 发布时间：2026-03-22 17:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z10vfguh

[$\text{Link}$](https://www.luogu.com.cn/problem/AT_arc081_c)

首先确定答案长度是容易的。从前往后/从后往前扫一遍，记录一下当前哪些字符用过，如果所有字符都用过就把答案加一并清空所有字符的记录。

这个东西的实际意义就是你要让所有长度为 $k$ 的子序列全部都能选了，再来看是否能在所有长度为 $k$ 的子序列后面接一个字符选出所有长度为 $k+1$ 的子序列。

确定了长度 $len$ 之后，我们考虑从前往后确定每一位。

如果当前选出来的前缀不为 $A$ 的子序列就直接选 ```a```。

否则我们找到最小的字符，使得加上这个字符后仍然有解。

记录 $last_{i,j}$ 为 $[i,n]$ 这个后缀，$j$ 最早出现的位置。听人说这个好像叫子序列自动机？

我们容易通过跳 $last$ 数组找到加上该字符之后当前前缀最早能被选出来的位置。再预处理一下每个后缀最多能选完长度为多少的子序列，即可判断能不能加。

时间复杂度 $O(n|\Sigma|)$。

::::info[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+10;
int n,last[N][26],cnt[N];
string s;
bitset<26>use;
signed main(){
  cin>>s;
  n=s.size();
  s=' '+s;
  for(int i=n;i>=1;--i){
    for(int j=0;j<26;++j)last[i][j]=last[i+1][j],cnt[i]=cnt[i+1];
    last[i][(int)(s[i]-'a')]=i;
    use[(int)(s[i]-'a')]=i;
    if(use.count()==26){
      use.reset();
      ++cnt[i];
    }
  }
  int now=1;
  for(int i=1;i<=cnt[1]+1;++i){
    if(now>n){
      cout<<"a";
      continue;
    }
    for(int j=0;j<26;++j){
      if(!last[now][j]){
        cout<<((char)(j+'a'));
        break;
      }
      if(i+cnt[last[now][j]+1]>=cnt[1]+1)continue;
      cout<<((char)(j+'a'));
      now=last[now][j]+1;
      break;
    }
  }
  cout<<"\n";
  return 0;
}
```

::::

---

### 题解 7：题解：AT_arc081_c [ARC081E] Don't Be a Subsequence

- 作者：Little_Fox_Fairy（UID 826774）
- 发布时间：2026-03-22 15:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tu8biuuv

子序列自动机板子题。

第一次看错题了以为是子串，如果是子串的话那么你直接建 SAM，然后遍历一遍找到未出现的第一个即可。

但现在这里是子序列，那么我们考虑子序列自动机，从根节点开始 bfs，未出现的第一个就是当前的答案。

```cpp
#include<bits/stdc++.h>
#define pii pair<int,int>
#define pb push_back 
#define eb emplace_back
#define rep(i,a,b) for (int i=(a);i<=(b);i++) 
#define Rep(i,a,b) for (int i=(a);i>=(b);i--)
using namespace std;
namespace fast_IO {
    // fast_IO...
} using namespace fast_IO;
const int N=2e5+10;

int n,m,a[N];
int nex[N][26],pre[N];
bitset<N> vis;
string s;
signed main() {
	cin>>s;n=s.size();s=" "+s;
	Rep(i,n,1) {
		nex[i][s[i]-'a']=i;
		rep(j,0,25) nex[i-1][j]=nex[i][j];
	}
	queue<int> q;q.push(0);
	while (!q.empty()) {
		int u=q.front();q.pop();
		rep(i,0,25) {
			int v=nex[u+1][i];
			if (!v) {
				string res;
				res+=char('a'+i);
				while (u) {
					res+=s[u];
					u=pre[u];
				}
				reverse(res.begin(),res.end());
				cout<<res<<endl;
				return (0-0);
			} else if (vis[v]) continue;
			pre[v]=u,vis[v]=1,q.push(v);
		}
	}
	return (0-0);
}
```

---

### 题解 8：题解 - [ARC081E] Don't Be a Subsequence

- 作者：aoeiuv（UID 793708）
- 发布时间：2024-10-29 18:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/w2x4d7yn

最终的答案一定可以是原串子序列和一个字符构成，我们在字符串末尾添一个空位置使它可以匹配到这个最后一个字符。由于是子序列，我们关心的是每个位置上一次出现字符 $c$ 的位置在哪里，可以 $\mathcal{O}(n)$ 预处理出 $pre_{i,c}$ 数组表示 $i$ 位置上一次出现 $c$ 在哪里，如果未出现过就指向 $0$，注意 $n+1$ 的位置也需要处理。

然后就可以进行 DP 了，记 $f_{i,c}$ 表示 $i$ 是从 $c$ 这个字符转移来的，到 $i$ 的最短的子序列的长度；$g_i$ 表示到 $i$ 的最短子序列，是从字符 $g_i$ 转移来的。有了 $pre$ 数组，转移方程就不难得到了 $f_{i,c} = f_{pre_{i,c},g_{pre_{i,c}}} + 1$，DP 过程中更新 $g$ 数组（$g$ 数组同时要满足字典序最小的约束），就可以实现 $\mathcal{O}(n)$ 转移了。

还需要输出的方案，可以从 $n+1$ 出发，令当前位置为 $p$，每次就跳到 $pre_{p,g_p}$，跳到 $0$ 返回即可。

样例 $3$ 没过？因为不满足字典序最小！字典序是越靠前的位置字符越小，DP 到后面考虑不了前面大小的问题。仔细思考后发现，我们可以先将原串反转，这样就可以原来字符串开头的位置就会被最后考虑到，输出方案的时候再反转回来即可。时间复杂度 $\mathcal{O}(n)$。


```cpp
#include <bits/stdc++.h>
using namespace std;

const int N = 2e5 + 5;

int n;

int pre[N][26],tong[26],f[N][27],g[N];

char s[N];

void out(int x){
    if (x == 0) return ;
    cout << (char)('a' + g[x]);
    out(pre[x][g[x]]);
}

int main(){
    scanf("%s",s + 1); n = strlen(s + 1);
    reverse(s + 1,s + n + 1);
    for (int i = 1;i <= n + 1;i++){
        for (int j = 0;j < 26;j++)
            pre[i][j] = tong[j];
        tong[s[i] - 'a'] = i;
    }
    memset(f,0x3f,sizeof(f));
    for (int i = 0;i <= n + 1;i++) g[i] = 26;
    for (int i = 0;i < 26;i++) f[0][i] = 0, g[0] = 0;
    for (int i = 1;i <= n + 1;i++){
        for (int j = 0;j < 26;j++){
            f[i][j] = f[pre[i][j]][g[pre[i][j]]] + 1;
            if (f[i][j] < f[i][g[i]])
                g[i] = j;
        }
    }
    out(n + 1);
    return 0;
}
```

---

### 题解 9：题解：AT_arc081_c [ARC081E] Don't Be a Subsequence

- 作者：GCSG01（UID 1032267）
- 发布时间：2026-10-12 21:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ckwfs1s0

模拟赛 T1 的加强版。

### 弱化版

给定一个数字串 $a (0 \le a_i \le 9)$，定义集合 $S(a)$ 表示 $a$ 的所有子序列构成的数字的集合。

求 $\operatorname{mex}(S(a))$。$\operatorname{mex}$ 定义为最小的未在集合中出现过的自然数

### Solution

考虑从小到大枚举答案的位数 $t$，那么如果要扩展到 $t+1$ 位，需要目前 $[0, 10^t)$ 中的每一个数在其前面找一个 $1, 2, ..., 9$，如果找不到说明存在一个 $t + 1$ 位的数无法被表示。

贪心的想，我们只需要对于每个数 $i$ 记录能表示出其的最短后缀 $g_i$，由于答案是要 $\operatorname{mex}$，因此只需要对于每个后缀 $i$ 维护 $f_i=\displaystyle\min_{g_j=i} j$ 即可。

回到这道题，无非是将 $0\le a_i \le 9$ 拓展到了 $0\le a_i \le 25$，照搬上面的做法即可。

---

### 题解 10：题解：AT_arc081_c [ARC081E] Don't Be a Subsequence

- 作者：Meickol（UID 729895）
- 发布时间：2026-04-21 22:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tsgs8bpm

思路很简单，比较典。考虑字典序最小，那么倒序 DP 即可。在序列自动机上 DP，DP 转移完后再倒推方案。


这里我定义子序列自动机 $nxt_{i,j}$ 表示 $i$ 位置右边（不含 $i$ 位置）第一次出现字符 $j$ 的位置。

倒序 DP，则 $f_{i}$ 表示从 $i$ 位置开始题意所要求的字符串的最短长度。


细节可见代码，代码中有注释，不难理解。

::::success[代码]
```cpp line-numbers
#define rep(x,y,z) for(int x=y;x<=z;x++)
#define per(x,y,z) for(int x=y;x>=z;x--)
const int N=2e5+5;
int n;
string s;
int nxt[N][26],lst[N];
void init(){
	rep(i,0,25) lst[i]=n+1;
	per(i,n,0){
		rep(j,0,25) nxt[i][j]=lst[j];
		if(i!=0) lst[s[i]-'a']=i;
	}
}
int f[N];
void solve(){
	cin>>s;
	n=s.size();
	s=" "+s;
	init();
	memset(f,0x3f,sizeof f);
	per(i,n,0){
		rep(j,0,25){
			int v=nxt[i][j];
			if(v==n+1){
				f[i]=1;
				break;
			}
			else{
				f[i]=min(f[i],f[v]+1);
			}
		}
	}
	int sz=f[0],u=0; // u 表示位置，sz 表示答案的子序列长度，显然答案的前sz-1位在原序列中有,而第sz位没有
	vector<char> ans;
	while(--sz){ // 处理前 sz-1 位，前 sz-1 位可以直接在 S 中找(根据 DP 转移倒推方案)
		rep(i,0,25){
			int v=nxt[u][i];
			if(v==n+1) continue;
			if(f[u]==f[v]+1){
				ans.push_back(s[v]);
				u=v;
				break;
			}
		}
	}
	rep(i,0,25){ // 答案的第 sz 位单独确认
		int v=nxt[u][i];
		if(v==n+1){
			ans.push_back(i+'a');
			break;
		}
	}
	for(auto x:ans) cout<<x;
}
```
::::

---

### 题解 11：题解：AT_arc081_c [ARC081E] Don't Be a Subsequence

- 作者：Kqixyurol（UID 1147171）
- 发布时间：2025-11-07 16:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nf9vyctv

记录下一个出现的位置，由于 queue 内部严格字典序递增，所以可以直接把每个位置使用了就标记。至于怎么记录，没有优化的时候可以考虑直接用数组模拟队列，记录下标即可。

# code
```
#pragma GCC optimize(3)
#pragma GCC optimize(2)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
using ld = long double;
using ull = unsigned long long;
using ai2 = array<int, 2>;
const int N = 2e5 + 10;
int n, pos[N][26], nxt[26];
bool vis[N];
string str;
struct Node {
	int u, lst;
} que[N << 8];
void dfs(int u) {
	if(!u) return ;
	dfs(que[u].lst);
	cout << str[que[u].u];
}
int main() {
	ios::sync_with_stdio(false);
	
	cin >> str;
	n = str.size();
	str = ' ' + str;
	for(int i = n; ~i; i --) {
		for(int j = 0; j < 26; j ++) pos[i][j] = nxt[j];
		if(i) nxt[str[i] - 'a'] = i;
	}
	int hh = 1, tt = 0;
	for(int i = 0; i < 26; i ++) {
		if(pos[0][i]) que[++ tt] = Node{pos[0][i], 0};
		else return cout << (char)(i + 'a') << '\n', 0;
	}
	while(hh <= tt) {
		auto [u, lst] = que[hh ++];
		vis[u] = true;
		for(int i = 0; i < 26; i ++) {
			if(pos[u][i]) {
				if(vis[pos[u][i]]) continue;
				vis[pos[u][i]] = true;
				que[++ tt] = Node{pos[u][i], hh - 1};
			} else {
				dfs(hh - 1);
				cout << (char)(i + 'a');
				return 0;
			}
		}
	}
	return 0;
}

```

---

### 题解 12：[ARC081E] Don&#39;t Be a Subsequence

- 作者：happybob（UID 332914）
- 发布时间：2023-07-30 13:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ge8g5lob

考虑建出子序列自动机，然后在上面广搜即可。因为是广搜，所以可以保证找出的是最短的符合条件的字符串。注意广搜时要判 `vis`。复杂度线性。

```cpp
#include <iostream>
#include <cstdio>
#include <algorithm>
#include <cmath>
#include <string>
#include <cstring>
#include <vector>
#include <queue>
using namespace std;

const int N = 5e5 + 5;
string s;
int n;
int son[N][26], nxt[26];
int pre[N];
bool vis[N];

void bfs()
{
	queue<pair<int, string> > q;
	q.push(make_pair(0, ""));
	while (q.size())
	{
		if (vis[q.front().first])
		{
			q.pop();
			continue;
		}
		vis[q.front().first] = 1;
		for (int i = 0; i < 26; i++)
		{
			q.front().second += (i + 'a');
			if (!son[q.front().first][i])
			{
				cout << q.front().second << "\n";
				return;
			}
			q.push(make_pair(son[q.front().first][i], q.front().second));
			q.front().second.pop_back();
		}
		q.pop();
	}
	//cout << vv.size() << "\n";
}

int main()
{
	ios::sync_with_stdio(0), cin.tie(nullptr), cout.tie(nullptr);
	cin >> s;
	n = s.size();
	s = (string)" " + s;
	for (int i = 0; i < 26; i++) nxt[i] = 1;
	for (int i = 0; i <= n; i++)
	{
		for (int j = 0; j < 26; j++)
		{
			nxt[j] = max(nxt[j], i + 1);
			for (int k = nxt[j]; k <= n; k++)
			{
				nxt[j] = k;
				if (s[k] - 'a' == j)
				{
					son[i][j] = k;
					break;
				}
			}
		}
	}
	bfs();
	return 0;
}
```

---

### 题解 13：[ARC081E] Don't Be a Subsequence 题解

- 作者：Whitely（UID 308106）
- 发布时间：2023-11-09 22:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/w1ple1sq

在整个串中未出现过的子序列在其子串中也不会出现，故考虑转移。

设 $f_i$ 为 $s_{1\dots i}$ 中未出现的最短子串中字典序最小的一个（即 $f_i$ 为一个字符串）。则答案为 $f_n$，对于初始状态，找最长的未出现全部 $26$ 个字母的最长前缀 $s_{1\dots i}$，则 $f_{1\dots i}$ 是易于处理的。

对于这个最长前缀后面的部分，进行状态转移。最朴素的想法是枚举子序列最后一位的位置 $j$，用 $f_{j-1}$ 稍加处理来更新 $f_i$。但这样很难维护 $f_{j-1}$ 在 $s_{1\dots i}$ 中的出现情况，需要对于后面所有 $s_k=s_i$ 的 $k$ 都有 $f_{j-1}$ 在 $s_{1\dots k-1}$ 中未出现。

这启示我们直接用每个字母最后一次出现的位置来更新当前状态。记 $pre_{i,c}$ 为最大的使得 $s_j=c$ 且 $j<i$ 的 $j$，则有 $f_i=\max_{c='a'}^{'z'}\{f_{pre_{i,c}-1}+c\}$，这里的 $+$ 表示字符串连接，$\max$ 既包含长度比较也包含字典序比较。

于是我们可以动态维护 $pre$，压掉第一位，$pre_c$ 表示当前位之前 $c$ 最后一次出现的位置。我们甚至可以把 $pre$ 放到一个 ```set``` 里，比较方式同上 $\max$，每次取最优更新当前状态即可。

代码如下（仅辅助理解上述描述，请勿参考）：
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 2e5 + 5, K = 150;
string a; string f[N];
struct node {
	char val; int pos;
	bool operator < (const node &rhs) const {
		string x = f[pos - 1], y = f[rhs.pos - 1];
		if (x.size() != y.size()) return x.size() < y.size();
		return x + val < y + rhs.val;
	}
};
int lst[K];
signed main() {
	ios :: sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> a;
	int n = a.size(), t = -1; a = ' ' + a;
	set<char> S;
	for (char c = 'a'; c <= 'z'; ++c) S.insert(c);
	f[0] = "a";	// 需要初始化 f[0] 的原因是如果后面某次以 s[1] 为上一个状态转移，若不处理 f[0] 会出现 f[i] = s[1] 的情况
	for (int i = 1; i <= n; ++i) {
		S.erase(a[i]);
		if (!S.size()) { t = i; break; }
		f[i] = *S.begin();
		lst[a[i]] = i;
	}
	if (t == -1) { cout << f[n] << '\n'; return 0; }
	set<node> s;
	for (char c = 'a'; c <= 'z'; ++c) s.insert({c, lst[c]});
	for (int i = t; i <= n; ++i) {
		s.erase(s.find({a[i], lst[a[i]]}));
		lst[a[i]] = i;
		s.insert({a[i], lst[a[i]]});
		f[i] = f[s.begin() -> pos - 1] + (s.begin() -> val);
	}
	cout << f[n] << '\n';
	return 0;
}
```

发现 MLE 了，原因是 $f$ 开了 ```string```，但是要比较字典序不能只记录前驱。

这里有一个小技巧，字典序比较相关 DP 可以从后往前转移，本题中只需要考虑从不同的字母转移过来，这样我们只需要在下一个状态长度最小的前提下使下一个字母的字典序最小即可，于是将 $f_i$ 的定义改变为 $s_{1\dots n}$ 中未出现子序列的最小长度（```int```），可以避免 MLE。

这样我们就可以每次转移记录后继，最终不断往后跳输出答案。具体地，记：
1. $fr_i$（```int```）： $f_i$ 取最优时对应子序列第一位的位置，可以在转移的时候一并记录。特别地，若 $i$ 无后继状态（即 $s_{1\dots n}$ 最短的未出现的子序列长度为 $1$），$fr_i=-1$。
2.  $ed_i$（```char```）：若 $i$ 无后继状态，$s_{i\dots n}$ 未出现的最小字母。

对于输出答案，第一位为 $s_{fr_1}$，因为 $fr_1$ 表示 $s_{1\dots n}$ 最优子序列的起始位置。记子序列这一位位置为 $i$，后面每次跳到 $fr_{i+1}$，对应着后面部分的最优子序列的起始位置。若 $fr_{i+1}=-1$ 即这一位后面还没有出现过所有字母，则输出 $ed_{i+1}$ 结束。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 2e5 + 5, K = 150;
string a;
int f[N], fr[N];
char ed[N];
struct node {
	char val; int pos;
	bool operator < (const node &rhs) const {
		if (f[pos + 1] != f[rhs.pos + 1]) return f[pos + 1] < f[rhs.pos + 1];
		return val < rhs.val;
	}
};
int fir[K];
signed main() {
	ios :: sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> a;
	int n = a.size(), t = -1; a = ' ' + a;
	set<char> S;
	for (char c = 'a'; c <= 'z'; ++c) S.insert(c);
	f[n + 1] = 1; fr[n + 1] = n + 1;
	for (int i = n; i >= 1; --i) {
		S.erase(a[i]);
		if (!S.size()) { t = i; break; }
		fr[i] = -1;
		f[i] = 1, ed[i] = *S.begin();
		fir[a[i]] = i;
	}
	if (t == -1) { cout << ed[1] << '\n'; return 0; }
	set<node> s;
	if (!fir['a']) fir['a'] = n;
	for (char c = 'a'; c <= 'z'; ++c) s.insert({c, fir[c]});
	for (int i = t; i >= 1; --i) {
		s.erase(s.find({a[i], fir[a[i]]}));
		fir[a[i]] = i;
		s.insert({a[i], fir[a[i]]});
		fr[i] = s.begin() -> pos;
		f[i] = f[fr[i] + 1] + 1;
	}
	int i = fr[1];
	while (1) {
		cout << a[i];
		if (fr[i + 1] == -1) { cout << ed[i + 1] << '\n'; break; }
		i = fr[i + 1];
	}
	return 0;
}
```

---

