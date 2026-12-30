# AT_cf16_exhibition_final_c Cheating Nim

- 难度：提高+/省选−（difficulty=4）
- 标签：博弈论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_cf16_exhibition_final_c

## 题目描述

猎豹和作弊者要玩尼姆游戏。这个游戏使用 $N$ 堆石子。最开始第 $i$ 堆有 $a_i$ 个石子。猎豹先手，双方轮流操作。每一回合，玩家可以选择一堆石子，并从中取走至少一个石子。无法进行操作时轮到的玩家判负。

然而，在游戏开始前，作弊者可以做一些手脚，使得无论猎豹如何操作，作弊者都能必胜。作弊者可以在游戏开始前，从每一堆中取走 $0$ 个或 $1$ 个石子，并吃掉。若有多种取法能保证作弊者必胜，作弊者希望吃掉的石子总数最少。

请你求出作弊者需要吃掉的最少石子数。如果无论如何作弊者都无法必胜，则输出 $-1$。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $a_1$ $a_2$ \ldots $a_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
3
2
3
4
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
3
100
100
100
```

### 样例输出 #2

```text
-1
```

## 提示

### 限制

- $1 \leq N \leq 10^5$
- $2 \leq a_i \leq 10^9$

### 样例解释 1

作弊者唯一能获胜的方法是从每一堆都取走一个石子并吃掉。

由 ChatGPT 4.1 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解 AT2228 【Cheating Nim】

- 作者：Lynkcat（UID 120911）
- 发布时间：2020-11-30 14:21
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/h96as0zj

$NIM$ 游戏板子题。

如果后手想要必胜，那么我们只需要使最终的异或和为 $0$ 即可。

于是我们可以考虑从低位到高位做，若当前位异或为 $1$ 那么就随便挑一个未被修改过的当前位为 $1$ 并且低位都为 $0$ 的位置将其 $-1$ 因为对于当前位，每一个能够被修改的值都是等价的。

```
//QwQcOrZ yyds!!!
#include<bits/stdc++.h>
#define inf 1000000005
#define int ll
#define N 1000005
using namespace std;
inline char gc(){static char buf[100000],*p1=buf,*p2=buf;return p1==p2&&(p2=(p1=buf)+fread(buf,1,100000,stdin),p1==p2)?EOF:*p1++;}
#define gc getchar
inline ll read(){char c=gc();ll su=0,f=1;for (;c<'0'||c>'9';c=gc()) if (c=='-') f=-1;for (;c>='0'&&c<='9';c=gc()) su=su*10+c-'0';return su*f;}
inline void write(ll x){if (x<0){putchar('-');write(-x);return;}if (x>=10) write(x/10);putchar(x%10+'0');}
inline void writesp(ll a){if(a<0){a=-a; putchar('-');}write(a); putchar(' ');}
inline void writeln(ll a){if(a<0){a=-a; putchar('-');}write(a); puts("");}
bool f1(int x,int y)
{
	if (y<64) return (x&((1ull<<(y+1))-1))==(1ull<<y);
	return x==(1ull<<y);
}
int n,a[N],cnt,ans,now;
bool bl;
bool vis[N];
signed main()
{
	n=read();
	for (ll i=1;i<=n;i++)
	{
		a[i]=read();
	}
	for (int j=0;j<=63;j++)
	{
		cnt=0;now=63-j;
		for (ll i=1;i<=n;i++)
		{
			if (a[i]&(1ull<<now)) cnt++;
		}
		if (cnt&1)
		{
			bl=0;
			for (ll i=1;i<=n;i++)
			{
				if (f1(a[i],now)&&!vis[i])
				{
					a[i]-=1;
					vis[i]=1;
					ans++;
					bl=1;
					break;
				}
			}
			if (!bl)
			{
				puts("-1");
				return 0;
			}
		}
	}
	writeln(ans);
}

---

### 题解 2：题解：AT_cf16_exhibition_final_c Cheating Nim

- 作者：_hxy_（UID 1803320）
- 发布时间：2026-09-25 21:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/es89z7mf

## 前置知识：
NIM 游戏，逐位确定。
## 思路解析：
NIM 板子，NIM 先手必应当且仅当每堆石子数量的异或和为不为 $0$，那么知道这个方法后，问题也就迎刃而解了。代码就是板子加逐位确定，因为每堆只能改变 $1$，所以只要关注最低位的 $1$，从高位到低位确定要不要改就好了，其他细节看我代码。不会 NIM 的可以先做 [P2197【模板】Nim 游戏](https://www.luogu.com.cn/problem/P2197) 这道题。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e5+10;
int a[N],b[N];
int ans,n,cnt;
int main(){
    cin>>n;
    for(int i=1;i<=n;i++){
        cin>>a[i];//输入
        cnt^=a[i];//NIM 精髓
        b[(int)log2(a[i]&-a[i])]=1;//用lowbit求最低位的1的位，并记录下来
    }
    for(int i=30;i>=0;i--){//从高位到低位进行枚举，因为高位可能导致低位产生1
        if(cnt&(1<<i)){//这一位需要被异或掉
            if(!b[i]){ans=-1;break;}//无法修改，无解
            cnt^=(1<<(i+1))-1;//改掉
            ans++;//累加答案
        }
    }
    cout<<ans;//输出
    return 0;
}
```

---

### 题解 3：题解 AT2228 【Cheating Nim】

- 作者：DevOvO（UID 172534）
- 发布时间：2019-05-21 14:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xd89bann

$\huge{\text{题意}}$

$\ \ \ \ $两个人玩$Nim$游戏，但后手打算在开始前偷偷作弊，将这$N$堆石子中的某几堆各拿走一颗石子，从而使自己必胜。问后手最少要拿走几颗石子。若无论如何也不能必胜，则输出$-1$。

-------------------

一看裸的$Nim$。后手要赢，只要让所有堆异或起来所得的$ans$为$0$即可。

由于要让$ans$变为$0$，所以$ans$在二进制下每一位都需要为$0$，所以只要把非零的位置异或成$0$就行。

我们先存一下每个$a_i$的二进制下从右往左第一位非零的位置$pos_i$（表达可能不大清楚的说），然后在枚举$ans$在二进制下的各位时，判断一下这一位在$pos_i$中是否存在即可。若存在则说明这一位是可以异或掉的。不存在就必输。

但我们发现，由于每一堆石子中只能拿走一颗石子，所以如果要将$ans$的这一位用某一个$a_i$的这一位异或掉的话，那么异或的值只能是$a_i-1$，那么$ans$的后面几位全部都得改变，这样就导致右边可能会有新的$1$出现。我们只要对新出现的$1$进行相同的查找与异或操作即可。实现起来，只要从左往右枚举就行。

由于$ans$每一位都要是零，所以每一个$1$都必须被消掉。所以得出的答案也必然是最优解。

不清楚的地方可以看主要代码。

```cpp
    k=0;
    for (int i=1; i<=n; ++i) {
        read (a[i]); ans^=a[i];
        for (int j=0; j<=30; ++j) {
            if (a[i]&(1<<j)) {//记录二进制下从右往左第一位非零的位置
                wei[j]=1; 
                break;
            }
        }
    }
    for (int i=30; i>=0; --i) {
        if (ans&(1<<i)) {//这一位需要被异或掉
            if (!wei[i]) return writeln (-1), 0;//不存在则必败
            ans^=(1<<(i+1))-1;//修改右边
            k++;//记录答案
        }
    }//核心代码
```

~~做的第一道尚无评定感觉不错~~

---

### 题解 4：题解：AT_cf16_exhibition_final_c Cheating Nim

- 作者：Lemon_eggplant（UID 1630197）
- 发布时间：2025-08-14 16:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/48xcslg6

## 题解：AT_cf16_exhibition_final_c Cheating Nim

### 思路解析：

这道题是 [P2197 【模板】Nim 游戏](https://www.luogu.com.cn/problem/P2197) 的模板题，Nim 游戏这道题代码较短，精华在于对于先手必胜当且仅当所有堆石子数量的异或和不为 $0$。代码如下：
```cpp
#include<bits/stdc++.h>
using namespace std;
int a[100010],z=0,n;
int main() {
    int t;
    cin>>t;
    while(t--) {
        cin>>n;
        z=0;
        for(int i=1;i<=n;i++) {
            cin>>a[i];
            z^=a[i];
        }
        if(z==0) {
            cout<<"No\n";
        }
        else {
            cout<<"Yes\n";
        }
    }
    return 0;
}
```
而这道题后手想要必胜，也就只需要使最终的异或和 $z$ 为 $0$ 即可。

板子已经提供给大家，只需要从低位往高位枚举，如果位异或为 $1$ 就修改，并不难。

代码先不附了，祝大家 AC 这道题。

---

