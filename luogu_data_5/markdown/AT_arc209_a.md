# AT_arc209_a [ARC209A] Bracket Game

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc209_a

## 题目描述

有一个只由 `(` 和 `)` 组成的字符串 $S$。

太郎和次郎将用这个字符串玩如下的游戏。

太郎先手，次郎后手，他们轮流选择并进行以下三种操作之一：

- 删除 $S$ 的第一个字符。
- 删除 $S$ 的最后一个字符。
- 宣告终止。

当 $S$ 的长度恰好变为 $K$，或有任意一方宣告终止时，游戏结束。游戏结束时，若 $S$ 是一个合法括号序列，则次郎获胜；否则，太郎获胜。

在游戏开始前，你会得到 $S$。请你判断当双方都采取最优策略时，谁会获胜。

你需要完成 $T$ 组测试，每组分别求解。

什么是一个合法括号序列？只要把字符串中连续的 `()` 作为一个子串删去，反复多次能将整个字符串删成空串，就认为它是一个合法括号序列。

## 输入格式

从标准输入读入，输入格式如下：

> $T$  
> $case_1$  
> $case_2$  
> $\vdots$  
> $case_T$

每组测试数据格式如下：

> $S$ $K$

## 输出格式

对于每组测试数据，如果太郎获胜则输出 `First`，如果次郎获胜则输出 `Second`。

## 样例

### 样例输入 #1

```text
4
(()())
2
(())()
2
(()
2
(()()())((()()(())()))
12
```

### 样例输出 #1

```text
Second
First
First
First
```

## 提示

### 样例解释 1

对于第一组测试数据，游戏可能的过程如下：

- 游戏开始前，$S$ 为 `(()())`。
- 太郎删除 $S$ 的第一个字符，变为 `()())`。
- 接下来，次郎删除 $S$ 的最后一个字符，变为 `()()`。
- 然后，太郎删除 $S$ 的最后一个字符，变为 `()(`。
- 接下来，次郎删除 $S$ 的最后一个字符，变为 `()`，此时 $S$ 的长度变为 $K=2$，游戏结束。
- 最终 $S$ 是一个合法括号序列，所以次郎获胜。

再比如，对于第三组测试数据，太郎可以在第一轮直接宣告终止获胜。

### 数据范围

- $1 \le T \le 10^5$
- $1 \le K < |S| \le 10^6$
- $S$ 是只包含 `(` 和 `)` 的字符串。
- $T$ 和 $K$ 是整数。
- 所有测试数据的 $|S|$ 之和不超过 $10^6$。

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_arc209_a [ARC209A] Bracket Game

- 作者：recloud（UID 1268457）
- 发布时间：2025-11-11 16:21
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/548aeehi

[A - Bracket Game](https://atcoder.jp/contests/arc209/tasks/arc209_a)

首先你发现对于每个人操作的时候，如果已经是它想要的东西，就会马上结束游戏。  
所以 1 会把匹配正确的删一个， 2 会把不匹配的删正确。

考虑括号的折线表达式。  
当这个玩意的折线有小于 0 的玩意出现的时候,此时就是不合法。  
我们知道，当一个完整的括号序被删掉一个，那么删一个把它变合法是唯一的。  
![](https://cdn.luogu.com.cn/upload/image_hosting/5blgmjsp.png)
对着一边猛攻！  
你发现 first 的目标就是把序列变成一个无论如何都修不好的序列。
那么考虑让中间的一个玩意的折线降到 0 以下。
![](https://cdn.luogu.com.cn/upload/image_hosting/2kmj1szt.png)
就是这样，但为什么只猛攻一边是对的？ 
![](https://cdn.luogu.com.cn/upload/image_hosting/nxhy8go9.png)
猛攻一定是最优的。  
不会有两边一起向内推进的情况，这样会有多余步数。  
当出现`()`的玩意时，加速推进。  
当出现`((`，`))`时，删一个另一边的，判断序列还是不是合法的。  
猛攻 $\frac{n-k}{2}$ 次，即一人拿一次。

维护一个区间最小值，然后对这个东西减去相对下降位置，这是对的。


## 赛时代码：
写的不好，当时只想到线段树维护区间最值了。
```
#include<bits/stdc++.h>
#include<bits/extc++.h>
#define lb long double
#define ls (id<<1)
#define rs (id<<1|1)
#define rep(i,l,r,k) for(int i=(l);i<=(r);i+=(k))
#define dep(i,r,l,k) for(int i=(r);i>=(l);i-=(k))
#define tep(ch,cr) for(auto ch:cr)
#define mk(a,b) make_pair(a,b)
#define me(a,b) memset(a,b,sizeof(a))
#define pb(x) push_back(x)
#define pr putchar
#define fi first
#define se second
#define wl while
using namespace std;
random_device rd;
unsigned int seed=rd();
mt19937 Rand(seed);
typedef pair<int,int> pii;
const int M=1e6+110,mod=1e9+7,Mod=998244353;
__gnu_pbds::gp_hash_table<string,int>ml;
inline int read(){int sum=0,k=1;char c=getchar();
	while(c>'9'||c<'0'){if(c=='-')k=-1;c=getchar();
	}while(c>='0'&&c<='9'){sum=sum*10+c-48;c=getchar();
	}return sum*k;
}inline void wr(int x){if(x<0) putchar('-'),x=-x;
	if(x>9) wr(x/10);return void(putchar(x%10+'0'));}
int T=1,n,k,ok,a[M],lx,rx,mi[M<<2];string s;
inline void bui(int id,int l,int r){
	if(l==r) return mi[id]=a[l],void();
	int Mid=(l+r)>>1;
	bui(ls,l,Mid);bui(rs,Mid+1,r);
	mi[id]=min(mi[ls],mi[rs]);
}
inline int ask(int id,int l,int r,int L,int R){
	if(l>=L&&r<=R) return mi[id];
	int Mid=(l+r)>>1,minn=(int)(10000000);
	if(Mid>=L) minn=min(minn,ask(ls,l,Mid,L,R));
	if(Mid<R)minn=min(minn,ask(rs,Mid+1,r,L,R));
	return minn;
} 
inline void solve(){
	cin>>s;n=(int)s.size();s=" "+s;k=read();
	ok=0;
	rep(i,1,n,1){//折线表达式
		if(s[i]=='(') a[i]=a[i-1]+1;
		else a[i]=a[i-1]-1;
		if(a[i]<0) ok=1;
	}
	//本身不合法
	if(ok||a[n]!=0) return puts("First"),void();
	//合法全保留
	if(k==n) return puts("Second"),void();
	//最后一定不合法,只剩奇数个
	if(k%2==1) return puts("First"),void();
	bui(1,1,n);
	lx=1,rx=n;ok=0;//从左到右
	rep(i,1,(n-k)/2,1){
		lx++;//拿走最左边
		if(s[lx]==')') lx++;//修正的方式是唯一的
		else{
			rx--;
			int minn=ask(1,1,n,lx,rx);//区间min
            //下降到0以下
			if(minn-ok==0) return puts("First"),void();
			ok++;//相对下降
		}
	}
	lx=1,rx=n,ok=0;//从右到左
	rep(i,1,(n-k)/2,1){
		rx--;//拿走最右边
		if(s[rx]=='(') rx--;
		else {
			lx++;
			int minn=ask(1,1,n,lx,rx);
			if(minn-ok==0) return puts("First"),void();
			ok++;//相对下降
		}
	}
	return puts("Second"),void();
}
signed main(){
	T=read();
	wl(T--) solve();
	return 0;
}
```

---

### 题解 2：题解：AT_arc209_a [ARC209A] Bracket Game

- 作者：bjq521（UID 1602684）
- 发布时间：2025-11-11 16:59
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/ers89rno

简单模拟题。

注意到以下几个性质：

1. 如果原序列本身不合法，先手可以直接结束比赛。
2. 如果原序列本身合法，那么一定会以“先手破坏，后手复原”的方式一直继续下去，直到序列只剩 $k$ 个时后手获胜，如果中途后手无法复原，那么先手获胜，其中“复原”指的是删除与它匹配的另一个括号。
3. 若 $k$ 是奇数，则先手一定必胜，因为最后一次删除后，后手没机会复原。
4. 合法括号序列开头一定是 `(`,末尾一定是 `)`，若先手删去一个 `(`，则与它匹配的 `)` 要么在它相邻的下一位，要么在序列末尾。
5. 先手的删除方式，要么只删头部，要么只删尾部，因为同时删头尾不仅对答案没有贡献，反而可能对后手有利。

这样就做完了，先预处理出括号匹配，判断先手直接结束的情况，然后分别从头和尾模拟，一次总共删 $\frac{n-k}2$ 次，如果中途不能复原，则直接输出 `First`。如果两次模拟结束都可以复原，则输出 `Second`。

这里纠正一个容易犯的错误：有人可能会想直接从连续 `()` 最少的一端枚举就行，这是不对的，如果开头和末尾括号是一对，那么两端连续 `()` 个数都是 $0$，但是第一步删除这俩后还要决策，具体的解决方案是，把头尾匹配的括号先撇了，然后贪心，或者直接像上文一样直接两头都试一遍就行，多出来的时间又不能捐给希望小学，还能帮你节省点脑细胞。

AC code：
```cpp
#include<iostream>
#include<cstdio>
#include<algorithm>
#include<cstring>
#include<vector>
#include<queue>
#define ll long long
using namespace std;
int k;
string s;
int p[1000006];
int st[1000006];
int top=0;
int main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	int T;
	cin>>T;
	while(T--){
		cin>>s;
		int n=s.size();
		s=' '+s;
		cin>>k;
		top=0;
		int fl=0;
		for(int i=1;i<=n;i++){
			if(s[i]=='('){
				st[++top]=i;
			}
			else{
				if(top==0){
					fl=1;
					break;
				}
				p[st[top]]=i;
				p[i]=st[top--];
			}
		}
		if(fl==1||k%2==1||top){
			cout<<"First"<<'\n';
			continue;
		}
		int R=n;
		int cnt=0;
		for(int i=1;cnt<(n-k)/2&&i<R;i++){
			cnt++;
			if(p[i]==i+1){i++;continue;}
			if(p[i]==R){R--;continue;}
			fl=1;
			break;
		}
		int L=1;
		cnt=0;
		for(int i=n;cnt<(n-k)/2&&i>L;i--){
			cnt++;
			if(p[i]==i-1){i--;continue;}
			if(p[i]==L){L++;continue;}
			fl=1;
			break;
		}
		if(fl==1) cout<<"First"<<'\n';
		else cout<<"Second"<<'\n';
	}
	return 0;
}
```
喵~~

---

### 题解 3：题解：AT_arc209_a [ARC209A] Bracket Game

- 作者：Esucu（UID 998906）
- 发布时间：2025-11-11 20:09
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ryzw079s

简单分析发现，一方可以宣布结束这个条件非常厉害。

如果到了先手，而当前不是合法括号串的时候他就会直接宣布结束。否则，先手删掉一边括号，那后手就必须删掉与其对应的括号，不然再下一轮先手就直接宣布结束，获胜了。

那么可以先判掉简单的情况，即一开始不是合法括号串或 $k$ 为奇数，此时先手必胜。

那我们就只要考虑先手的决策，因为后手的决策是固定的。先手希望找到一个括号 $p$，使得与其对应的括号 $q$ 在删除 $p$ 后的串的内部，即后手无法删掉 $q$。

由于有 $k$ 的限制，先手肯定希望让串变得不合法的步数越少越好，不然后手能一直维持串合法直到串长为 $k$，这样后手就获胜了。

考虑先手的决策过程：

- 如果头与尾是相匹配的括号，即括号串形如 $(\dots)$，那删哪端都无所谓，因为后手会删掉另一端的。那就直接删掉头和尾，继续决策。

- 否则，如果与头（或尾）匹配的括号在串的内部，即括号串形如 $(())\dots()$，先手必胜。

- 否则，括号串都有一段前缀和后缀满足相匹配的括号是相邻的，即括号串形如 $()()\dots()()$，先后手都操作一次就相当于删掉最前面或最后面的一**对**括号。此时我们可以找到满足该性质的极长前缀和后缀，为了使步数最少，先手肯定一直删最前面的那个括号，或一直删最后面的括号，这取决于前缀和后缀哪个更短。在删完这一段极长前缀或极长后缀以后，要么变为空串，要么变成第二种情况，那博弈就结束了，把此时的串长和 $k$ 比较一下就能判断出哪方赢了。

有点抽象，看代码就理解了。

code:

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e6+5;
int T,n,k,skk[N],top,to[N],l,r,sl,sr;
char s[N];
void solve(){
	scanf("%s%d",s+1,&k); n=strlen(s+1);
	sl=sr=top=0;
	if(k&1) return puts("First"),void();
	for(int i=1;i<=n;i++){
		if(s[i]=='(') skk[++top]=i;
		else{
			if(s[skk[top]]=='(') to[skk[top]]=i,to[i]=skk[top],top--;
			else skk[++top]=i;
		}
	}
	if(top) return puts("First"),void();
	l=1,r=n;
	while(r-l+1>k){
		if(to[l]==r) l++,r--;
		else if(to[l]!=l+1||to[r]!=r-1) return puts("First"),void();
		else break;
	}
	for(int i=l;i<=r;i+=2){
		if(to[i]==i+1) sl++;
		else break;
	}
	for(int i=r;i>=l;i-=2){
		if(to[i]==i-1) sr++;
		else break;
	}
	if(r-l+1-2*min(sl,sr)>k) puts("First");
	else puts("Second");
}
signed main(){
	scanf("%d",&T);
	while(T--) solve();
	return 0;
}

```

---

### 题解 4：题解：[ARC209A] Bracket Game

- 作者：dongzirui0817（UID 905593）
- 发布时间：2025-11-09 22:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/jpvnhqk9

好题，要挖的结论挺深的。

来看一堆结论。下面定义一个字符串是好的，当且仅当该字符串是个正确的括号序列。

当然如果大人您注意力惊人，那可以不用看结论了。

- - -

::::info[结论 $1$]{open}
Taro 发现字符串不好，他就赢了；Jiro 发现字符串是好的，他就赢了。
::::

::::info[结论 $2$]{open}
当 Taro 得到的字符串是好的，那么他一定可以通过某种方式，使字符串变不好。  
这也说明，Jiro 一直是被动方，因为 Taro 永远可以解除 Jiro 对他的威胁。
::::

所以 Jiro 赢的方式只有一种：扛到最后。那么往这个方向去想即可，于是又有了以下结论。

::::info[结论 $3$]{open}
如果 $|S|-K$ 为奇数，那么 Jiro 必输。  
由结论 $2$ 可推出 Jiro 最多顺利在 $\frac{|S| - K-1}2$ 轮时把好的字符串扔给 Taro，如果不顺利直接就输了。但 Jiro 还是可以把不好的字符串再还回去，此时游戏刚好结束，Jiro 就输了。
::::

::::info[结论 $4$]{open}
当 Taro 拿走了开头的 `(`，现在开头为 `)`，那么 Jiro 可以扛过去；当 Taro 拿走了末尾的 `)`，现在开头为 `(`，那么 Jiro 也可以扛过去。  
比如 `()()()`，Taro 拿走了开头，那么 Jiro 可以接着拿开头的 `)`，就扛过去了。
::::

::::info[结论 $5$]{open}
当 Taro 手上的字符串中最短的好的前缀或后缀长度大于 $2$，且非本身，那么 Jiro 就输了。  
比如样例的 Case 2：`(())()`。Taro 可以把开头的 `(` 拿走，此时 Jiro 无言以对。
::::


那么推导完成。

- - -

对于 $S$，先判 $|S|-K$ 是否为偶数，是奇数了话，由结论 $3$ 得 Taro 赢。然后判字符串是不是好的，如果不好，由结论 $1$ 得 Taro 赢。否则由结论 $5$，Taro 一定会尽可能得消出一个长度最短且好又不为本身的前（后）缀来把 Jiro 创飞。想消成这样，就要以最少轮数达成，即消 `()` 形式最少。

那么左右两边都消一下，然后选更优方案。如果消成结论 $5$ 了，轮数又没达到 Taro 就赢了。如果发现消不出来，那 Jiro 赢。

否则就有两种情况：

1. 已经是结论 $5$ 的形式了，但左右两边均没为 `()` 的前缀和后缀。
2. 被一对括号包起来的合法序列。

那么我们可以像 $O(n)$ 求表达式的值一样来求。设 $C_i$ 为最大的 $j$ 满足区间 $(i,j)$ 都被 $i$ 和 $j$ 包起来了。这可以用 $l_j$ 表示最近的深度（括号包起它的对数）为 $j$ 的最大值辅助解决。

```
int cnt = 0;
for (int i = 1 ; i <= n ; i++) l[i] = -1;
l[0] = 0;
for (int i = 1 ; i <= n ; i++) {
    if (s[i] == '(') ++cnt;
    else {
        --cnt;
        if (cnt < 0) break;
    }
    c[i] = l[cnt] + 1, l[cnt] = i;
}
```

那么对于上述的两种情况对应的区间 $[L, R]$，如果 $C_R>L$ 就是情况 $1$，反之为情况 $2$。

是情况 $1$ 就结束了，如果是情况 $2$ 就把括号拆了继续做下去，直到轮数达标，也就是 Jiro 扛过来了。

下面上代码。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int T, k;
string s;
int l[1000010], c[1000010];

int main() {
	cin >> T;
	for ( ; T-- ; ) {
		cin >> s >> k;
		s = " " + s;
		int n = s.size() - 1;
		if ((n - k) % 2 || n % 2) puts("First");
		// 如果 (n - k) % 2 == 1，那么 Taro 胜。n % 2 == 1 纯粹是让代码跑更快。
		else {
			int cnt = 0;
			for (int i = 1 ; i <= n ; i++) l[i] = -1;
			l[0] = 0;
			for (int i = 1 ; i <= n ; i++) {
				if (s[i] == '(') ++cnt;
				else {
					--cnt;
					if (cnt < 0) break;
				}
				c[i] = l[cnt] + 1, l[cnt] = i;
			}
			
			if (cnt) puts("First");	// 非合法括号序列
			else {
				int front = 1, rear = n;
				int i = 0;
				for ( ; i < (n - k) / 2 ; ) {
					int L = front, R = rear;
					int u = 0, v = 0;
					while (L + 1 <= R && s[L] == '(' && s[L + 1] == ')')
						L += 2, ++u;	// 把左边的 () 全拆下来
					if (L >= R) {	// 如果全是 ()
						i = (n - k) / 2;
						break;
					}
					while (s[R - 1] == '(' && s[R] == ')')
						R -= 2, ++v;	// 把右边的 () 全拆下来
					if (u < v) front = L, i += u;	// 取最小值
					else rear = R, i += v;
					if (i >= (n - k) / 2) break;
					if (u || v) break;	// 如果左右至少有一个 ()
					if (c[rear] != front) break;	// 情况 1
					while (i < (n - k) / 2 && front < rear && c[rear] == front)
						++i, ++front, --rear;	// 拆包着的括号
				}
				if (i >= (n - k) / 2) puts("Second");
				else puts("First");
			}
		}
	}
	return 0;
}
```

---

### 题解 5：[ARC209A] Bracket Game

- 作者：Genius_Star（UID 979266）
- 发布时间：2026-08-08 16:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7rulp1y5

简单手玩题。

### 思路：

显然，如果刚开始 $S$ 都不是合法括号串，先手可以直接宣布结束获得胜利；同理，如果最后 $k$ 是奇数，后手永远收到的是奇数位，不可能胜利。

对于一般的情况，初始是合法的，$k$ 是偶数，因为任意一方有宣告比赛结束的权力，所以游戏一定是：

- 合法，不合法，合法，不合法……

这样交替下去的，看起来先手特别牛逼，每次删一个后后手都需要存在一个删的方法使得合法，手玩一下：

- 如果 $S$ 是 $(S')$：先手怎么删，后面删另外一边依旧合法。

- 如果 $S$ 是 $()\cdots()(S')$：先手删最右边那个，后手不可能合法。

- 如果 $S$ 是 $()\cdots()(S')()\cdots()$：先手肯定是找一个策略，从一边开始一直往里删，直到撞到了 $(S')$；所以显然是找一边 $()$ 最少的删过去。

那么这题就解决了，先手策略一定是先把第一种情况删完，变成第三种情况，选择一边一直删进去成为第二种情况后字符串不合法直接宣告胜利。

那么输的情况，显然就是在第一和第三种情况删的途中长度变为 $k$ 了，求出具体删的数量，和 $k$ 比大小即可。

时间复杂度为 $O(n)$。

### 完整代码：

```cpp
 #include<bits/stdc++.h>
#define ls(k) k << 1
#define rs(k) k << 1 | 1
#define fi first
#define se second
#define add(x, y) ((x + y >= mod) ? (x + y - mod) : (x + y))
#define dec(x, y) ((x - y < 0) ? (x - y + mod) : (x - y))
#define popcnt(x) __builtin_popcount(x)
#define open(s1, s2) freopen(s1, "r", stdin), freopen(s2, "w", stdout);
using namespace std;
typedef __int128 __;
typedef long double lb;
typedef double db;
typedef unsigned long long ull;
typedef long long ll;
const int N = 2e6 + 10;
inline ll read(){
    ll x = 0, f = 1;
    char c = getchar();
    while(c < '0' || c > '9'){
        if(c == '-')
          f = -1;
        c = getchar();
    }
    while(c >= '0' && c <= '9'){
        x = (x << 1) + (x << 3) + (c ^ 48);
        c = getchar();
    }
    return x * f;
}
inline void write(ll x){
	if(x < 0){
		putchar('-');
		x = -x;
	}
	if(x > 9)
	  write(x / 10);
	putchar(x % 10 + '0');
}	
int T, n, k;
int pre[N];
char s[N];
inline void solve(){
	scanf("%s", s + 1);
	n = strlen(s + 1);
	k = read();
	if(n & 1){
		puts("First");
		return ;
	}
	stack<int> stk;
	int sum = 0;
	for(int i = 1; i <= n; ++i){
		if(s[i] == '(')
		  ++sum, stk.push(i);
		else{
			if(stk.empty()){
				puts("First");
				return ;
			}
			--sum, pre[i] = stk.top(), stk.pop();
		}
		if(sum < 0){
			puts("First");
			return ;
		}
	}
	if(sum != 0){
		puts("First");
		return ;
	}
	if(k & 1){
		puts("First");
		return ;
	}
	int l = 1, r = n, t =0 ;
	for(int i = n; i >= 1 && l <= r; --i){
		if(s[i] == ')' && pre[i] == n - i + 1)
		  ++l, -- r, t += 2;
		else
		  break;
	}
	if(l > r){
		puts("Second");
		return ;
	}
	int mn = 1e9;
	for(int i = l; i <= r; i += 2){
		if(s[i] == s[i + 1]){
			mn = min(mn, (i - l));
			break;
		}
	}
	for(int i = r; i >= l; i -= 2){
		if(s[i] == s[i - 1]){
			mn = min(r - i, mn);
			break;
		}
	}
	if(n - t - mn <= k)
	  puts("Second");
	else
	  puts("First");
}
int main(){
	T = read();
	while(T--)
	  solve();
	return 0;
}
```

---

### 题解 6：题解：AT_arc209_a [ARC209A] Bracket Game

- 作者：Timmylyx（UID 750943）
- 发布时间：2025-11-15 22:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hj0a72m4

不难发现，如果一开始括号序列不合法，则先手结束游戏并胜利。

那么开始的序列一定长度为偶数，显然后手接到的序列总是长为奇数，那么他不可能结束（这样就输了），那么他的策略是不停地拖延时间，等待长度达到强制结束长度时，且中途不断给先手一个合法字符串。

特殊的，如果强制结束长度为奇数，则后手毫无胜算。

那么最大的问题是如何拖延时间。（下假设 $A,B$ 表示某个合法字符串）。

把 $S$ 写成 $((..(A)..))$ 的形式。那么先手删除哪一边，后手删除对面，那么可以保持合法并删成 $A$，坚持轮数为外层括号的数量。

如果此时 $A=()()()...()()$，那么可以坚持到结束。

否则写成 $A=()()..()(B)()...()()$ 的形式，那么先手想让后手坚持轮数少，那么他会选择 $()$ 少的一端进行狂删，那么后手为了保持合法只能也朝这个方向狂删，那么坚持的轮数是 $()$ 的数量。

那么剩下的字符串一定可以写成 $(B)()()...()$ 或 $()...()()(B)$，**且至少有一组 $()$**。 那么先手删除没有 $()$ 的一侧，后手无法操作，拖延结束。

总坚持轮数 $cnt$ 为两阶段的坚持轮数之和，最后只需要判断坚持不动时是否已经强制结束即可，即 $cnt\times2\ge n-k$。

代码：
```cpp
#include <bits/stdc++.h>
using namespace std;
int pr[1000010];
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0); 
	int t; cin>>t;
	while (t--){
		string s; int k; cin>>s>>k;
		int n=s.size(),err=0;
		s=' '+s; stack<int> sk;
		for (int i=1; i<=n; i++){
			if (s[i]=='(') sk.push(i);
			else if (sk.empty()) err=1;
			else pr[i]=sk.top(),pr[sk.top()]=i,sk.pop();
		} 
		if (err||sk.size()||k%2==1){
			cout<<"First\n";
		}
		else{
			int cnt=0,id=1;
			while (id<=n/2&&pr[id]==n-id+1) cnt+=2,id++;
			int lcnt=0,rcnt=0,l=id,r=n-id+1;
			while (l<=n-id+1&&s[l]=='('&&s[l+1]==')') l+=2,lcnt+=2;
			while (r>=id&&s[r]==')'&&s[r-1]=='(') r-=2,rcnt+=2;
			cnt+=min(lcnt,rcnt);
			cout<<(cnt>=n-k?"Second":"First")<<"\n";
		}
	}
}
```

---

### 题解 7：题解：AT_arc209_a [ARC209A] Bracket Game

- 作者：Solwek（UID 684960）
- 发布时间：2025-11-10 13:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8fif51ci

省流：直接模拟即可。

考虑如果一开始括号串就不合法，那先手直接结束即可。否则当前括号串一定合法，而他不管删开头还是删结尾，后手显然都只有一种将括号序列重新变合法的方案，也就是说后手的选择是随着先手的选择确定的并且是唯一的，那么只需要考虑先手会执行什么策略即可。

因为当括号串长度变成 $k$ 之后后手就赢了，所以先手肯定要尽快把这个串破坏掉。

如果串是 $(S)$ 这样的，那这一轮肯定只能删这个最外面的括号了。

否则串肯定是是 $()()...()S()()...()$ 的样子。

那么我们肯定是选择 $()$ 出现次数最少的那一边去删掉，那么用一个线段树来判断是否合法即可。

时间复杂度 $O(n\log n)$。

[代码](https://atcoder.jp/contests/arc209/submissions/70827350)。

---

### 题解 8：题解：AT_arc209_a [ARC209A] Bracket Game

- 作者：SnowTrace（UID 580036）
- 发布时间：2025-11-10 12:09
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/2koph8p1

有意思的题。

把简单的情况判掉，如果 $k$ 是奇数或者 $n$ 是奇数一定是先手胜。

首先，一方可以停下来这一个操作看上去很神秘，尝试分析这个操作。

如果是先手停下来了一步，此时如果括号序列已经合法，则后手也停下，后手胜利。因此先手一定在括号序列不合法的时候停下，然后后手再进行操作。

由于我们已经保证了 $n$ 是偶数，因此先手此时操作时串长是偶数，后手操作完串长变成奇数，也就是后手操作完括号序列一定不合法。

结论：对于任意一个括号串（不一定合法），不可能同时满足，删去其第一个字符后它是合法括号串，删去其最后一个字符后它是合法括号串。

证明考虑反证，合法的必要条件是左右括号数量相等，这意味着如果两边删去都合法，则第一个字符和最后一个字符一定相等。

然后容易发现，此时必然删不出两个合法括号序列，假设第一个和最后一个字符都是 $\text{(}$，此时我们删去第一个字符，最后一个字符此时是 $\text{(}$，一定不合法。

 有了这个结论，我们可以知道，先手此时继续操作，也存在一种方式让括号序列继续不合法，而后手不存在一种策略能使括号合法，因此**先手进行某轮操作时，如果括号序列已经不合法，则先手必胜**。

也就是说，**后手如果想要赢，必须保证后手每次操作完括号序列时刻都合法**。

分析一下这个条件。

先手现在可以选择删掉第一个括号，或者最后一个括号。

后手必须保证先手删完后他可以删掉与先手删掉的括号匹配的括号。

设 $mat_i$ 表示第 $i$ 个括号与 $mat_i$ 匹配。

也就是每次先手操作时必须满足以下两个条件之一（$n$ 是当前长度）：

1. $mat_1 = n,mat_n = 1$
2. $mat_1 = 2,mat_n = n-1$

否则先手操作一次后，后手没有办法让括号序列变得合法。

此时先手的策略是，尽可能快的走到不满足上面两个条件的状态（因为有长度限制，如果没有在 $n-k$ 步内到达则后手必胜）。

实际上先手的策略是要么一直删最左边的括号，要么一直删最右边的括号，删到第一个不合法的位置（或者没有），手画一下容易看出来这样是对的，因为合法的条件很苛刻，它要求字符串必须形如 $\text{(((()()()())))}$ 的结构，一旦中间出现其他的嵌套就不合法。

只需要模拟这个过程判断即可。

---

### 题解 9：题解：AT_arc209_a [ARC209A] Bracket Game

- 作者：ElderFour（UID 644055）
- 发布时间：2026-01-03 16:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/dntkgvam

## 简要题意
给定一个括号序列。现在有先手和后手，每人每一个回合可以进行以下操作。
- 删掉最前面的字符。
- 删掉最后面的字符。
- 宣布结束。

在序列长度恰好为 $k$ 时，强制结束。在结束时，如果当前的序列是一个合法的序列，那么后手获胜，否则先手获胜。问若给定序列和 $k$，如果先手存在必胜策略，那么输出 `First` 否则输出 `Second`。
## 解析
观察一下样例，不难发现，如果后手没有办法使得被先手破坏的序列合法，那么后手就输了。具体的，在先手删完一个字符之后，如果与之对应的括号并不在两端，那么后手就输了。而我们是可以在线性时间内求出每一个位置的括号对应的括号的位置的。

那么我们考虑该怎样删可以确定答案。如果说有一个位置，先手删掉之后后手没有办法把对应的删掉，那么就赢了。那么显然先手总是删相同的一边是最优的。因此我们分别模拟一边删后和删前，如果两种都赢不了就只能让后手赢了。

最后还有一些细节需要注意。
- 如果是挨在一起的括号要跳过。
- 一开始就不合法就是先手胜。
- $k$ 为奇数先手胜（只要一直不结束就行）。

代码如下：
```cpp
//code by ElderFour
#include<bits/stdc++.h>
using namespace std;
const long long N=1000010;
long long p[N],k,stk[N],cnt,T,n;
string st;
bool flag;
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>T;
	while(T--)
	{
		cin>>st>>k;
		n=st.size();
		st=' '+st;
		cnt=0;
		flag=0;
		for(int i=1;i<=n;i++)//处理对应位置 
		{
			if(st[i]=='(')stk[++cnt]=i;	
			else
			{
				if(!cnt)
				{
					flag=1;
					break;
				}
				p[stk[cnt]]=i;
				p[i]=stk[cnt];
				cnt--;
			}
		}
		if(flag)
		{
			cout<<"First\n";
			continue;
		}
		if(cnt)
		{
			cout<<"First\n";
			continue;
		}
		if(k%2==1)
		{
			cout<<"First\n";
			continue;
		}
		flag=0;
		long long len=n,R=n;
		for(int i=1;i<=n;i++)//正向模拟 
		{
			len--;
			if(p[i]>i+1&&p[i]!=R)
			{
				flag=1;
				break;
			}
			if(p[i]==i+1)len--,i++;
			if(p[i]==R)len--,R--;
			if(len==k)break;
		}
		if(flag)
		{
			cout<<"First\n";
			continue;
		}
		len=n;
		long long L=1;
		for(int i=n;i>=1;i--)//反向模拟 
		{
			len--;
			if(p[i]<i-1&&p[i]!=L)
			{
				flag=1;
				break;
			}
			if(p[i]==i-1)len--,i--;
			if(p[i]==L)L++,len--;
			if(len==k)break;
		}
		if(flag)
		{
			cout<<"First\n";
			continue;
		}
		else cout<<"Second\n";
	}
	return 0;
}
```

---

### 题解 10：题解：AT_arc209_a [ARC209A] Bracket Game

- 作者：_Acheron_（UID 984018）
- 发布时间：2025-11-17 16:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gqko1e2a

## 题意

有两个人（这次怎么不是高桥和青木了？？）在长为 $n$ 的括号序列上博弈。两个人轮流操作。每次操作可以取走括号序列的第一个或最后一个符号，或者直接结束游戏。或者序列长度达到 $k$ 也会强制结束。如果结束时，这个括号序列是合法的，那么后手获胜，否则先手获胜。当两个人都绝顶聪明时，问最后谁会获胜。

## 思路

由于后手非常难获胜，我们先讨论后手获胜的条件。

条件 1：初始是合法括号序列。

显然，不然先手可以直接喊停。

条件 2：$k$ 是偶数。

通过一个观察得到：后手如果想要赢，一定是通过剩 $k$ 个结束。他自己是不可能喊停的。

如果他自己喊停，那么先手操作后为一个合法的括号序列。也就是说，在上一步中，先手无论删前还是删后都是合法括号序列。而且先手没有喊停，说明这时候括号序列合法，容易发现这是不可能的。

所以 $k$ 一定要是偶数。

然后，我们可以预测一些两人的行动。

情况 1：目前括号序最左边和最右边相对应。

先后手肯定轮流把最外面的括号拆开。然后可以转换成情况 2。

情况 2：目前括号序最左边和最右边不对应。

考虑先手怎样做能够获胜：

如果先手拿了最左边的括号，并且和它对应的括号不在左边第二个，那么后手拿不到，直接寄了。

所以说，如果在序列的左右两边，不是简单而没有嵌套的小括号，那么后手就会直接寄。

例如，`()()(()())()` 这种情况在左右两边都有简单小括号，后手目前还不会寄；`(()())(())()` 这种情况，左边没有简单小括号，后手就直接寄了。

所以先手的目标是找到一边没有简单小括号的情况。因为只要一边满足就行了，所以先手肯定疯狂往一边拿。当拿完了某一边的简单小括号后还能够操作，先手就赢了，否则后手赢。

于是策略就是：

先把最外层的括号拆开，再疯狂拿一边，如果后手不能拿，先手就获胜，否则后手获胜。

结束。

## code

[click](https://atcoder.jp/contests/arc209/submissions/70841962)

---

### 题解 11：题解：AT_arc209_a [ARC209A] Bracket Game

- 作者：Binah_cyc（UID 760171）
- 发布时间：2025-11-10 16:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yygikpy6

第一次打 ARC，打的还挺好，写题解记录一下。

接下来称 Taro 为**先手**，称 Jiro 为**后手**，一个合法的括号序列成为一个**匹配**的括号序列。

显然如果某个人叫停可以获得胜利则必定叫停，所以我们只考虑先手手里的括号匹配的，后手手里的括号序列失配的情况。

发现后手必须要通过一次操作使得这个括号序列匹配，考虑何时能够达成这个目标。

观察样例可以发现，如果序列是形如 `(A)` 的形式时，后手可以通过删除与先手相反的一侧的字符使这个括号保持匹配。如果序列是形如 `()A()` 的形式时，后手可以通过删除与先手同侧的字符使这个括号序列匹配。

显然操作次数越多对先手越不利，故先手一定会选择操作次数最少的一种方式。首先双方会将最外侧包裹着的括号删除掉。随后，由于删哪个括号的主动权掌握在先手手中，先手肯定是会选择 `()` 较少的一侧并删除那一侧的所有括号。这时，后手必定无法将其调整为匹配的括号序列。

综上，可以计算出当先手主动叫停时的序列长度并与 $K$ 比较，根据大小关系分讨即可。代码十分好写，不放了。

博弈论怎么这么难讲啊！

---

### 题解 12：题解：AT_arc209_a [ARC209A] Bracket Game

- 作者：xiao7_Mr_10_（UID 961149）
- 发布时间：2025-11-10 11:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vf6q9cy2

分类讨论。

首先先手的赢面是很大的，没有 $K$ 的制约先手必胜，接下来我们来逐步分析其策略。

第一，如果串本身不合法先手必胜。第二，考虑 $K$ 是奇数的情况，此时先手一定能通过某些操作使得这个串非法，依旧是先手必胜。

否则，很大程度上先手和后手的策略是固定了的，首先考虑形如 $((......))$ 的括号串，两人的策略一定是直接分别把前缀和后缀删除，这样就只需要考虑形如 $()......()$ 的问题，同理，我们取前后缀**较短**的那一边 $()$ 数量进行统计。

容易发现，后手唯一能赢的场面一定在于能在删除过程中使得其长度不超过 $K$，因为先手不得不照着这个方向删，直到满足长度为 $K$ 的性质，然后后手一锤定音。

综上所述，两者决策固定的情况下，如果串在删除时能够做到使括号串的长度不超过 $K$ 则后手必胜，反之先手必胜。注意，这意味着我们同时也需要在删除 $((......))$ 时判断答案。

时间复杂度 $O(n)$，实现有点细节，但不多。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=1e6+5;
int t,K,a[N],st[N],n,top;
string s;
void work(){
	cin >> s >> K;n=s.size();s=" "+s;top=0;
	for(int i = 1;i <= n;i++){
		if(s[i]=='(')st[++top]=i;
		else{
			if(!top){
				cout << "First\n";//串非法，先手必胜
				return; 
			}a[i]=st[top];
			a[st[top]]=i;top--;
		}
	}
	if(top){
		cout << "First\n";//同上。 
		return;
	}
	if(K&1){
		cout << "First\n";//K为奇数那么括号不合法，先手必胜。
		return; 
	}
	int l = 1,r = n;//考虑剥离((....))形式的括号 
	while(l<=r&&a[l]==r){
		l++,r--;
		if(r-l+1==K){//K合法，后手必胜 
			cout << "Second\n";
			return;
		}
	}
	int lval=0,rval=0;//计算前/后缀能删除的极长子串() 
	while(s[l+lval]=='('&&s[l+lval+1]==')')lval+=2;
	while(s[r-rval]==')'&&s[r-rval-1]=='(')rval+=2;
	if(r-l+1-min(lval,rval)<=K)cout << "Second\n";
	else cout << "First\n";
}
signed main(){
	//freopen(".in","r",stdin);
	//freopen(".out","w",stdout);
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin >> t;
	while(t--)work();	
	return 0;
}

```

---

